"""Offuscamento dei dati personali negli screenshot del manuale.

Il manuale e' pubblico e indicizzabile: ragioni sociali, nomi e cognomi,
partite IVA, codici fiscali, telefoni, cellulari ed email non devono restare
leggibili, nemmeno se lo screenshot viene da un archivio dimostrativo.

Due reti, in cascata:

1. **Per controllo.** Le maschere sono dialog MFC: ogni campo e' una finestra
   figlia con un identificatore numerico che `resource.h` traduce in un nome
   parlante (`IDC_CLI_RAGSOC`, `IDC_FOR_PIVA`...). Le regole in
   `regole-privacy.yml` lavorano su quei nomi: e' il modo deterministico, non
   dipende da cosa c'e' scritto a video.
2. **Per testo (OCR).** Rete di sicurezza per griglie ed elenchi, dove i dati
   non stanno in un controllo per campo. Riconosce email, partite IVA, codici
   fiscali e numeri di telefono per forma. Richiede Tesseract, quindi e'
   facoltativa: si attiva con --ocr.

I dati vengono **cancellati**, non sfocati: al loro posto resta il colore di
fondo con una barra grigia di lunghezza fissa. Fino al 25/12/2026 si usava
sfocatura piu' pixelatura, ma con blocchi cosi' piccoli le lettere si
intuivano ancora e il testo si poteva in parte ricostruire.
"""

import fnmatch
import os
import re
import shutil
import unicodedata
from pathlib import Path

from PIL import Image

MARGINE = 2  # qualche pixel oltre il bordo del controllo, per sicurezza

RE_SENSIBILI = [
    re.compile(r"[\w.+-]+@[\w-]+\.[\w.]{2,}"),                      # email
    re.compile(r"\b[A-Z]{6}\d{2}[A-Z]\d{2}[A-Z]\d{3}[A-Z]\b", re.I),  # codice fiscale
    re.compile(r"\b\d{11}\b"),                                       # partita IVA
    re.compile(r"\b(?:\+39[\s.]?)?3\d{2}[\s.]?\d{6,7}\b"),           # cellulare
    re.compile(r"\b0\d{1,3}[\s./-]?\d{5,8}\b"),                      # fisso
]


def carica_regole(percorso: Path) -> dict:
    import yaml

    if not percorso.exists():
        return {}
    return yaml.safe_load(percorso.read_text(encoding="utf-8")) or {}


def nomi_dei_controlli(radice_sorgenti: Path) -> dict:
    """Numero del controllo -> nomi simbolici.

    Facile e' diviso in piu' progetti, ognuno con il suo resource.h, e lo
    stesso numero puo' avere nomi diversi in maschere diverse: per questo il
    valore e' una lista e la regola scatta se **almeno un** nome corrisponde.
    """
    mappa = {}
    for header in radice_sorgenti.rglob("resource.h"):
        try:
            testo = header.read_text(encoding="cp1252", errors="replace")
        except OSError:
            continue
        for m in re.finditer(r"^\s*#define\s+(IDC_\w+)\s+(0x[0-9A-Fa-f]+|\d+)", testo, re.M):
            mappa.setdefault(int(m.group(2), 0), set()).add(m.group(1))
    return {k: sorted(v) for k, v in mappa.items()}


def _corrisponde(nomi, motivi) -> bool:
    return any(fnmatch.fnmatch(n.upper(), m.upper()) for n in nomi for m in motivi)


def regioni_da_controlli(controlli, regole, mappa_nomi, maschera_id="") -> list:
    """`controlli`: lista di dict {id, classe, testo, rect} in coordinate
    relative alla finestra catturata."""
    motivi = regole.get("per_nome_controllo") or []
    classi_griglia = [c.upper() for c in (regole.get("classi_griglia") or [])]
    per_maschera = (regole.get("per_maschera") or {}).get(maschera_id) or {}
    motivi_extra = per_maschera.get("aggiungi") or []
    esclusi = per_maschera.get("escludi") or []

    regioni = []
    for c in controlli:
        nomi = mappa_nomi.get(c["id"], [])
        if nomi and _corrisponde(nomi, esclusi):
            continue
        sensibile = _corrisponde(nomi, motivi + motivi_extra)
        if not sensibile and c["classe"].upper() in classi_griglia:
            sensibile = bool(per_maschera.get("offusca_griglie", regole.get("offusca_griglie", False)))
        if sensibile:
            regioni.append(tuple(c["rect"]))

    for r in per_maschera.get("rettangoli") or []:
        regioni.append(tuple(r))
    return regioni


def _tesseract():
    """pytesseract cerca tesseract.exe nel PATH: appena installato non c'e'
    ancora, e in un terminale gia' aperto il PATH e' quello vecchio. Qui si
    guarda anche nei posti dove finisce di solito."""
    try:
        import pytesseract
    except ImportError:
        return None

    if not shutil.which("tesseract"):
        candidati = [
            r"C:\Program Files\Tesseract-OCR\tesseract.exe",
            r"C:\Program Files (x86)\Tesseract-OCR\tesseract.exe",
            os.path.expandvars(r"%LOCALAPPDATA%\Programs\Tesseract-OCR\tesseract.exe"),
            os.path.expandvars(r"%LOCALAPPDATA%\Tesseract-OCR\tesseract.exe"),
        ]
        for percorso in candidati:
            if os.path.exists(percorso):
                pytesseract.pytesseract.tesseract_cmd = percorso
                break
        else:
            return None
    return pytesseract


def _leggi(immagine, pytesseract):
    """L'italiano migliora il riconoscimento ma il pacchetto lingua puo' non
    esserci: in quel caso si ripiega sulla lingua predefinita."""
    for lingua in ("ita", None):
        try:
            return pytesseract.image_to_data(
                immagine, output_type=pytesseract.Output.DICT,
                **({"lang": lingua} if lingua else {}),
            )
        except Exception:
            continue
    return None


# --------------------------------------------------------------- per etichetta

CLASSI_ETICHETTA = ("AfxOleControl42", "Static")
CLASSI_CAMPO = ("Edit", "ComboBox", "RichEdit20W", "RICHEDIT50W")


def _sigla(testo: str) -> str:
    """Forma confrontabile di un'etichetta: 'Rag. Sociale 1/Cognome' e
    'Rag. Soc. 1 / Cognome' non devono essere due cose diverse."""
    testo = unicodedata.normalize("NFKD", testo or "")
    testo = "".join(c for c in testo if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9*]", "", testo.lower())


def _aggancia(sigla: str, motivo: str) -> bool:
    """I motivi dicono CHE COSA contiene il campo, non come comincia la sua
    etichetta.

    fnmatch ancora il confronto a entrambi i capi, quindi 'fornitore*' non
    vedeva 'Descrizione Fornitore' ed 'email' non vedeva 'Contatto Email': due
    colonne di ragioni sociali e un indirizzo di posta sarebbero finiti nel
    manuale in chiaro (trovato il 23/09/2026 sulla finestra dei movimenti di
    centro di costo). Un motivo che non comincia gia' con * viene percio'
    cercato anche preceduto da altro; le eccezioni di etichette_escluse
    restano ancorate, perche' allargarle toglierebbe protezione invece di
    darne.
    """
    if fnmatch.fnmatch(sigla, motivo):
        return True
    nucleo = motivo.strip("*")
    return bool(nucleo) and fnmatch.fnmatch(sigla, f"*{nucleo}*")


def fattore_dpi() -> float:
    """Di quanto lo schermo e' scalato rispetto ai 96 DPI di riferimento.

    Le soglie in pixel di regole-privacy.yml sono tarate al 100%. Le catture
    invece seguono il DPI: al 150% un campo da 45 unita' di dialog ne misura
    101, e una soglia fissa a 70 smette di distinguere il campicino del codice
    dal campo del nome. Fuori da Windows, o se la chiamata non riesce, 1.0 —
    cioe' il comportamento di prima.
    """
    try:
        import ctypes

        utente = ctypes.windll.user32
        if hasattr(utente, "GetDpiForSystem"):
            punti = utente.GetDpiForSystem()
        else:
            dc = utente.GetDC(0)
            punti = ctypes.windll.gdi32.GetDeviceCaps(dc, 88)  # LOGPIXELSX
            utente.ReleaseDC(0, dc)
        return (punti or 96) / 96.0
    except Exception:
        return 1.0


def regioni_da_etichette(controlli, regole, maschera_id="", scala=None) -> list:
    """Riconosce i campi da coprire dall'etichetta che il lettore vede a video.

    Il numero del controllo non serve: in Facile lo stesso numero ricompare in
    maschere diverse con nomi diversi (l'id 295 e' insieme IDC_CLI_D_START e
    IDC_CLI_FIRST_VAL2), quindi una regola sui nomi copre cose a caso. Le
    etichette invece sono quelle stampate accanto al campo: 'Telefono' e'
    'Telefono' in tutte le maschere.

    Nelle dialog di Facile l'etichetta precede il campo sulla stessa riga, e i
    campi che seguono la ereditano finche' non ne arriva un'altra.

    L'etichetta NON si riconosce dall'identificatore. Con le vecchie PVTEXT3D
    era un controllo senza id, e per un periodo il filtro si e' basato su
    quello; ma le maschere convertite a CRSALabel hanno bisogno di un id vero
    per il DDX_Control, quindi le loro etichette ne hanno uno (in
    IDD_TCN_SUBAPPALTATORE sono gli 8475-8482). Filtrando su id == 0 quelle
    maschere risultavano senza etichette e non veniva coperto NIENTE, in
    silenzio: il 23/09/2026 la ragione sociale del fornitore sarebbe finita nel
    manuale in chiaro. Conta la classe, il testo e la riga, non il numero.
    """
    motivi = [_sigla(e) for e in (regole.get("etichette_sensibili") or [])]
    per_maschera = (regole.get("per_maschera") or {}).get(maschera_id) or {}
    motivi += [_sigla(e) for e in (per_maschera.get("aggiungi_etichette") or [])]
    esclusi = [_sigla(e) for e in (regole.get("etichette_escluse") or [])
               + (per_maschera.get("escludi_etichette") or [])]
    # la soglia e' in pixel a 96 DPI: va portata alla scala della cattura,
    # altrimenti su uno schermo scalato non esclude piu' niente
    if scala is None:
        scala = fattore_dpi()
    larghezza_minima = int(per_maschera.get("larghezza_minima",
                                            regole.get("larghezza_minima", 70)) * scala)

    def sensibile(testo: str) -> bool:
        s = _sigla(testo)
        if not s or any(fnmatch.fnmatch(s, m) for m in esclusi):
            return False
        return any(_aggancia(s, m) for m in motivi)

    regioni = []
    etichetta = None
    for c in controlli:
        testo = (c.get("testo") or "").strip()
        if c["classe"] in CLASSI_ETICHETTA and testo:
            etichetta = c
            continue
        if c["classe"] not in CLASSI_CAMPO or not etichetta:
            continue
        # solo i campi sulla stessa riga dell'etichetta: senza questo vincolo
        # un'etichetta si trascina dietro mezza maschera
        if abs(c["rect"][1] - etichetta["rect"][1]) > 8:
            continue
        # il campicino del codice accanto alla descrizione non contiene nomi
        if c["rect"][2] < larghezza_minima:
            continue
        if sensibile(etichetta["testo"]):
            regioni.append(tuple(c["rect"]))
    # Campi che l'etichetta non raggiunge: l'indirizzo dell'intestatario nel
    # documento di vendita sta sulla riga sotto, ed e' uno Static, non un
    # campo. Si indicano per numero, che dentro una sola maschera e' sicuro
    # (il problema dei numeri condivisi, sopra, e' fra maschere diverse).
    ids = set(per_maschera.get("controlli") or [])
    regioni += [tuple(c["rect"]) for c in controlli if c.get("id") in ids]
    return regioni


# ----------------------------------------------------------- barra del titolo


def _quota_del_prefisso(intero: str, prefisso: str):
    """Che frazione della didascalia occupa la sua parte fissa.

    La misura del font di sistema non coincide con i pixel della cattura — la
    barra del titolo la disegna il tema, a una scala sua — ma il RAPPORTO fra
    le due lunghezze si', ed e' quello che serve. None quando non si riesce a
    misurare: allora si copre tutto il titolo, che e' la scelta prudente.
    """
    if not prefisso or not intero.startswith(prefisso):
        return None
    try:
        import win32con
        import win32gui
        import win32ui

        lf = win32gui.SystemParametersInfo(win32con.SPI_GETNONCLIENTMETRICS)["lfCaptionFont"]
        hdc = win32gui.GetDC(0)
        try:
            dc = win32ui.CreateDCFromHandle(hdc)
            dc.SelectObject(win32ui.CreateFont({"name": lf.lfFaceName,
                                                "height": lf.lfHeight,
                                                "weight": lf.lfWeight}))
            tutto = dc.GetTextExtent(intero)[0]
            parte = dc.GetTextExtent(prefisso)[0]
        finally:
            win32gui.ReleaseDC(0, hdc)
        return parte / tutto if tutto else None
    except Exception:
        return None


def regione_titolo(immagine, titolo: str, alt_banda: int, regole: dict) -> list:
    """Copre i dati che Facile scrive nella barra del titolo.

    La barra non e' un controllo, quindi nessuna delle regole per etichetta la
    guardava. Ma diverse maschere ci attaccano un dato del cliente dopo un
    separatore — `SAL Subappaltatore - <ragione sociale>`, scritto a mano con
    SetWindowText quando la finestra si apre — e quel nome finiva nel manuale
    in chiaro (trovato il 23/09/2026 su IDD_TCN_SUB_SAL_GEST).

    Si copre solo cio' che segue il separatore: la didascalia fissa e' quella
    che identifica la maschera e deve restare leggibile. `alt_banda` e'
    l'altezza della zona non-client in cima alla finestra; a zero non si copre
    niente, perche' non si saprebbe dove guardare.
    """
    titolo = (titolo or "").strip()
    if not titolo or alt_banda <= 0:
        return []

    prefisso = ""
    for sep in (regole.get("titolo_separatori") or []):
        taglio = titolo.find(sep)
        if taglio > 0 and (not prefisso or taglio + len(sep) < len(prefisso)):
            prefisso = titolo[:taglio + len(sep)]
    if not prefisso or prefisso == titolo:
        return []

    # colonne della banda che contengono testo: la didascalia e' scura sul
    # fondo chiaro, mentre i pulsanti di sistema sono troppo chiari per contare
    grigia = immagine.convert("L")
    px = grigia.load()
    alto, basso = int(alt_banda * 0.30), int(alt_banda * 0.85)
    if basso <= alto or basso > grigia.height:
        return []
    colonne = [x for x in range(6, grigia.width - 6)
               if any(px[x, y] < 170 for y in range(alto, basso))]
    if not colonne:
        return []
    # ci si ferma al primo vuoto largo: dopo la didascalia, sulla destra, ci
    # sono i pulsanti di sistema, e quando la finestra e' attiva la X e'
    # abbastanza scura da passare per testo. Contandola, la didascalia
    # risultava lunga il triplo e il taglio cadeva nel vuoto: la regione non
    # copriva piu' niente e, non avendo inchiostro, veniva pure scartata.
    sinistra = destra = colonne[0]
    salto = max(int(alt_banda * 1.2), 24)
    for c in colonne[1:]:
        if c - destra > salto:
            break
        destra = c

    quota = _quota_del_prefisso(titolo, prefisso)
    x = sinistra + int((destra - sinistra) * quota) if quota is not None else sinistra
    x = max(min(x, destra), sinistra)
    return [(max(x - 2, 0), max(alto - 2, 0), destra - x + 6, basso - alto + 4)]


# ------------------------------------------------------------------- griglie

def _senza_barre(rett, controlli) -> tuple:
    """Le barre di scorrimento stanno dentro l'ingombro della griglia e hanno
    un bordo scuro su ogni riga: lasciarle dentro fa credere che i dati
    arrivino fino in fondo."""
    x, y, larg, alt = rett
    for c in controlli:
        if "SCRLBAR" not in c["classe"].upper() and "SCROLLBAR" not in c["classe"].upper():
            continue
        bx, by, blarg, balt = c["rect"]
        if bx + blarg <= x or bx >= x + larg or by + balt <= y or by >= y + alt:
            continue
        if blarg < balt and bx > x + larg / 2:      # barra verticale a destra
            larg = min(larg, bx - x)
        elif balt < blarg and by > y + alt / 2:     # barra orizzontale in basso
            alt = min(alt, by - y)
    return x, y, larg, alt


def regioni_da_griglia(immagine, controlli, regole, maschera_id="") -> list:
    """Le griglie (SPR32A80_SpreadSheet, cioe' FarPoint Spread) sono un unico
    controllo disegnato: le celle non esistono come finestre. Si copre allora
    la colonna intera, riconosciuta dalla sua intestazione.

    Con Tesseract la colonna si trova da sola; senza, servono le frazioni
    scritte a mano in regole-privacy.yml.
    """
    classi = [c.upper() for c in (regole.get("classi_griglia") or [])]
    per_maschera = (regole.get("per_maschera") or {}).get(maschera_id) or {}
    intestazioni = [_sigla(e) for e in (regole.get("colonne_sensibili") or [])]
    # colonne che sono sensibili solo in questa maschera: "Descrizione" non lo
    # e' in generale, ma nei sottoconti contiene i numeri dei conti correnti
    intestazioni += [_sigla(e) for e in (per_maschera.get("aggiungi_colonne") or [])]

    regioni = []
    for c in controlli:
        if not any(c["classe"].upper().startswith(k) for k in classi):
            continue
        x, y, larg, alt = _senza_barre(c["rect"], controlli)
        if larg < 100 or alt < 60:
            continue

        colonne = per_maschera.get("colonne")
        if colonne:
            for frazione in colonne:
                da, a = float(frazione[0]), float(frazione[1])
                regioni.append((x + int(larg * da), y, int(larg * (a - da)), alt))
            continue

        regioni += _colonne_da_ocr(immagine, (x, y, larg, alt), intestazioni)
    return regioni


def _linee_scure(matrice, minimo: float = 0.8, delta: int = 10) -> list:
    """Colonne (o righe, se si passa la trasposta) piu' scure delle vicine su
    quasi tutta l'altezza: sono i divisori disegnati dalla griglia. Il testo
    non passa questo filtro perche' occupa solo la fascia centrale."""
    import numpy as np

    trovate = []
    for i in range(2, matrice.shape[1] - 2):
        vicini = (matrice[:, i - 2] + matrice[:, i + 2]) / 2
        if (matrice[:, i] < vicini - delta).mean() >= minimo:
            trovate.append(i)
    gruppi = []
    for x in trovate:
        if gruppi and x - gruppi[-1][-1] <= 3:
            gruppi[-1].append(x)
        else:
            gruppi.append([x])
    return [int(sum(g) / len(g)) for g in gruppi]


def _fine_dei_dati(g, fondo: int) -> int:
    """Ultima riga della griglia che contiene qualcosa.

    Sotto l'ultima riga scritta c'e' solo sfondo: sfocarlo si vedrebbe come
    una banda sfumata in mezzo al vuoto. Si guarda tutta la larghezza in una
    volta — una colonna puo' avere celle vuote a meta' elenco, l'elenco no —
    saltando la colonna dei numeri di riga a sinistra, che ha un bordo scuro
    su ogni riga e da solo falserebbe la misura.
    """
    import numpy as np

    altezza, larghezza = g.shape
    ultima = fondo
    for y in range(fondo, altezza, 4):
        fascia = g[y:y + 4, 30:max(31, larghezza - 4)]
        if fascia.size == 0:
            break
        if (np.abs(fascia - np.median(fascia)) > 40).mean() > 0.004:
            ultima = y + 4
    return ultima


def _colonne_da_ocr(immagine, rett, motivi) -> list:
    """Colonne da coprire in una griglia disegnata.

    L'intestazione non si legge bene insieme al resto — Tesseract sulla
    griglia intera salta proprio la riga dei titoli — quindi si procede in
    due tempi: prima si trovano i divisori delle celle guardando i pixel,
    poi si legge una cella per volta, ingrandita.
    """
    import numpy as np
    from PIL import Image, ImageOps

    pytesseract = _tesseract()
    if not pytesseract:
        return []

    x, y, larg, alt = rett
    griglia = immagine.crop((x, y, x + larg, y + alt))
    g = np.array(ImageOps.grayscale(griglia), dtype=float)

    alto = min(int(alt * 0.25), 120)
    orizzontali = _linee_scure(np.ascontiguousarray(g[:alto].T))
    fondo = next((v for v in orizzontali if v > 8), None)
    if not fondo:
        return []

    banda = np.ascontiguousarray(g[2:max(3, fondo - 2)])
    divisori = [0] + _linee_scure(banda) + [larg]
    basso = _fine_dei_dati(g, fondo)

    regioni = []
    for i in range(len(divisori) - 1):
        x0, x1 = divisori[i], divisori[i + 1]
        if x1 - x0 < 14:
            continue
        cella = griglia.crop((x0, 2, x1, fondo - 1))
        cella = ImageOps.autocontrast(ImageOps.grayscale(
            cella.resize((cella.width * 4, cella.height * 4), Image.LANCZOS)))
        try:
            testo = pytesseract.image_to_string(cella, config="--psm 7").strip()
        except Exception:
            continue
        if not any(_aggancia(_sigla(testo), m) for m in motivi):
            continue
        if basso > fondo:
            regioni.append((x + x0, y + fondo, x1 - x0, basso - fondo))
    return regioni


def regioni_da_ocr(immagine: Image.Image) -> list:
    """Rete di sicurezza: cerca a video le forme tipiche dei dati personali."""
    pytesseract = _tesseract()
    if not pytesseract:
        return []
    dati = _leggi(immagine, pytesseract)
    if not dati:
        return []
    regioni = []
    for i, parola in enumerate(dati["text"]):
        parola = (parola or "").strip()
        if not parola:
            continue
        if any(r.search(parola) for r in RE_SENSIBILI):
            regioni.append(
                (dati["left"][i], dati["top"][i], dati["width"][i], dati["height"][i])
            )
    return regioni


def _ha_inchiostro(zona: Image.Image, soglia: int = 25) -> bool:
    """Un campo vuoto e' una macchia di colore uniforme. Coprirlo lo fa
    sembrare disabilitato e sporca la schermata senza proteggere niente:
    conviene coprire solo dove c'e' davvero qualcosa scritto. Il bordo del
    controllo si scarta restringendo il ritaglio."""
    l, a = zona.size
    if l > 8 and a > 8:
        zona = zona.crop((3, 3, l - 3, a - 3))
    grigi = zona.convert("L")
    minimo, massimo = grigi.getextrema()
    return (massimo - minimo) >= soglia


def _copri(zona: Image.Image) -> Image.Image:
    """Sostituisce la zona con il solo sfondo, piu' una barra grigia.

    Ogni riga di pixel diventa di un solo colore, quello del fondo: delle
    lettere non resta niente da ricostruire. La barra dice al lettore che li'
    c'e' un dato coperto e ha lunghezza fissa, per non rivelare quanto era
    lungo il testo.
    """
    import numpy as np

    a = np.asarray(zona.convert("RGB")).astype(int)
    alt, larg = a.shape[:2]
    # il fondo della riga e' il colore piu' frequente nella zona: il testo ne
    # occupa sempre la parte minore
    n = np.empty_like(a)
    for y in range(alt):
        colori, quanti = np.unique(a[y], axis=0, return_counts=True)
        n[y] = colori[quanti.argmax()]
    # dove il testo e' piu' largo del vuoto la riga prenderebbe il SUO colore, e
    # lascerebbe una traccia: si confronta con le righe vicine e si scarta
    margine = MARGINE + 2                       # il bordo del campo resta
    colonna = n[:, 0].copy()
    for y in range(margine, alt - margine):
        vicine = colonna[max(margine, y - 6):min(alt - margine, y + 7)]
        n[y] = np.median(vicine, axis=0).astype(int)
    if alt <= 60:
        # negli elenchi (zone alte) niente barra: le righe si contano gia'
        meta, spess = alt // 2, max(1, alt // 10)
        fine = min(int(larg * 0.6), 150)
        if fine > 12:
            n[meta - spess:meta + spess, 8:fine] = (n[meta, 0] * 0.78).astype(int)
    return Image.fromarray(n.astype("uint8"))


def applica(immagine: Image.Image, regioni: list, salta_vuoti: bool = True) -> Image.Image:
    fuori = immagine.copy()
    L, A = fuori.size
    for x, y, w, h in regioni:
        x0, y0 = max(0, x - MARGINE), max(0, y - MARGINE)
        x1, y1 = min(L, x + w + MARGINE), min(A, y + h + MARGINE)
        if x1 - x0 < 3 or y1 - y0 < 3:
            continue
        zona = fuori.crop((x0, y0, x1, y1))
        if salta_vuoti and not _ha_inchiostro(zona):
            continue
        fuori.paste(_copri(zona), (x0, y0))
    return fuori

# Writes the site's pages from one template (English at the root, German in de/). Run: python make-pages.py
# Edit the text here, not the generated .html files. APP_LINK is filled in once the app is live.
import io, os

APP_LINK = 'https://apps.apple.com/app/id6842217255'  # live since 2026-12-07
EMAIL = 'mediavanity@gmail.com'
ZW_FAQ_EN = 'https://www.zwilling.com/us/magazine/faqs-app-exit.html'
ZW_FAQ_DE = 'https://www.zwilling.com/de/magazin/faqs-app-exit.html'

def page(lang, path, title, desc, body, nav):
    up = '../' if '/' in path else ''
    other = {'en': ('de/', 'Deutsch'), 'de': ('../', 'English')}[lang]
    get = ('<p class="card"><b>{}</b> {}</p>'.format(
        'SealKeeper for iPhone' if lang == 'en' else 'SealKeeper fürs iPhone',
        f'{"is free on the App Store." if lang == "en" else "gibt es kostenlos im App Store."}</p><p><a href="{APP_LINK}"><img src="https://toolbox.marketingtools.apple.com/api/v2/badges/download-on-the-app-store/black/{"en-us" if lang == "en" else "de-de"}" alt="{"Download on the App Store" if lang == "en" else "Laden im App Store"}" height="54"></a>' if APP_LINK
        else ('coming to the App Store in December 2026.' if lang == 'en' else 'ab Dezember 2026 im App Store.')))
    return f'''<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <meta name="apple-itunes-app" content="app-id=6842217255">
  <link rel="icon" href="{up}assets/icon.svg" type="image/svg+xml">
  <link rel="apple-touch-icon" href="{up}assets/apple-touch-icon.png">
  <link rel="stylesheet" href="{up}assets/site.css">
</head>
<body>
  <div class="wrap">
    <div class="top">
      <a class="brand" href="{up}{'de/' if lang == 'de' else ''}"><img src="{up}assets/icon.png" alt="">SealKeeper</a>
      <nav>{nav}<a href="{other[0] if lang == 'en' else '../'}" lang="{'de' if lang == 'en' else 'en'}">{other[1]}</a></nav>
    </div>
  </div>
  <main class="wrap">
{body}
{get}
  </main>
  <footer><div class="wrap"><span>SealKeeper · {'Not affiliated with ZWILLING.' if lang == 'en' else 'Nicht mit ZWILLING verbunden.'}</span><span><a href="mailto:{EMAIL}">{EMAIL}</a></span></div></footer>
</body>
</html>
'''

NAV_EN = '<a href="./">Support</a><a href="zwilling-app-alternative.html">ZWILLING app ending</a><a href="privacy.html">Privacy</a>'
NAV_DE = '<a href="./">Hilfe</a><a href="zwilling-app-eingestellt.html">ZWILLING-App eingestellt</a><a href="datenschutz.html">Datenschutz</a>'

SUPPORT_EN = f'''    <h1>SealKeeper: freezer inventory</h1>
    <p class="lead">An iPhone app that remembers what's in your vacuum boxes, bags and freezer. Scan the QR code on a box or bag (or read its NFC sticker), say what's inside, and choose when to be reminded. No account, no ads, no tracking: your list stays on your iPhone.</p>
    <div class="card"><b>Questions, problems or ideas?</b> Email <a href="mailto:{EMAIL}">{EMAIL}</a>. Please include your iPhone model and iOS version. SealKeeper needs iOS 16 or later.</div>
    <h2>Which boxes and bags work?</h2>
    <p>Any container with a QR code: the codes on vacuum boxes and bags (including ZWILLING Fresh &amp; Save), or SealKeeper's own printable labels (Pro) on any box, jar or bag. NFC stickers work too. Open SealKeeper first and tap <b>Scan a box</b>: the iPhone's Camera app would open the code's web link instead.</p>
    <h2>Moving from the ZWILLING app?</h2>
    <p>Before the ZWILLING app stops on 31 December 2026, export your data in it (tab <b>Du</b> → <b>F&amp;S-Daten exportieren</b>) or take screenshots of its lists. In SealKeeper, tap <b>Import my list</b> and choose the exported file or the screenshots. If the file doesn't include each box's code, SealKeeper asks the first time you scan a box which of your imported items is inside. <a href="zwilling-app-alternative.html">More about the ZWILLING app ending</a>.</p>
    <h2>Reminders</h2>
    <p>You choose each reminder date; SealKeeper never guesses how long food keeps. On the morning of that date you get one notification (one per day, however many items). Reminders can be turned on or off under <b>More</b>, and in the iPhone's Settings › Notifications.</p>
    <h2>The camera or NFC doesn't work</h2>
    <p>Check Settings › SealKeeper › Camera. iPhone 8 and iPhone X can't scan live: SealKeeper offers to read the code from a photo instead. NFC stickers are read by holding the top edge of the iPhone near the sticker.</p>
    <h2>Sharing with my household, and backups</h2>
    <p>Under <b>More</b> › <b>Save or send my list</b> you get one file. Keep it in Files or iCloud Drive as a backup, or send it to someone at home: opening it in their SealKeeper adds your entries to theirs. Nothing is deleted when lists are merged.</p>
    <h2>What does Pro include?</h2>
    <p>A one-time purchase: printable sheets of 21 QR labels for any container (use freezer-safe labels or cover them with clear tape), a spreadsheet export, and your own storage places such as a cellar or second freezer. Everything else is free.</p>
    <h2>Languages</h2>
    <p>English, German, French, Italian, Spanish and Portuguese, following your iPhone's language (or choose one under <b>More</b>).</p>'''

SUPPORT_DE = f'''    <h1>SealKeeper: Gefrierschrank-App</h1>
    <p class="lead">Eine iPhone-App, die sich merkt, was in Ihren Vakuumboxen, Beuteln und im Gefrierschrank ist. QR-Code auf Box oder Beutel scannen (oder den NFC-Aufkleber lesen), Inhalt eintragen und selbst wählen, wann erinnert wird. Kein Konto, keine Werbung, kein Tracking: Ihre Liste bleibt auf Ihrem iPhone.</p>
    <div class="card"><b>Fragen, Probleme oder Ideen?</b> Schreiben Sie an <a href="mailto:{EMAIL}">{EMAIL}</a>. Bitte iPhone-Modell und iOS-Version angeben. SealKeeper braucht iOS 16 oder neuer.</div>
    <h2>Welche Boxen und Beutel funktionieren?</h2>
    <p>Jeder Behälter mit QR-Code: die Codes auf Vakuumboxen und -beuteln (auch ZWILLING Fresh &amp; Save) oder die druckbaren SealKeeper-Etiketten (Pro) auf jeder Box, jedem Glas und Beutel. NFC-Aufkleber funktionieren ebenfalls. Öffnen Sie zuerst SealKeeper und tippen Sie auf <b>Box scannen</b>: Die Kamera-App des iPhones würde stattdessen den Weblink des Codes öffnen.</p>
    <h2>Umstieg von der ZWILLING-App</h2>
    <p>Bevor die ZWILLING-App am 31. Dezember 2026 eingestellt wird, exportieren Sie dort Ihre Daten (Tab <b>Du</b> → <b>F&amp;S-Daten exportieren</b>) oder machen Sie Screenshots der Listen. In SealKeeper auf <b>Meine Liste importieren</b> tippen und die exportierte Datei oder die Screenshots wählen. Enthält die Datei die Codes der Boxen nicht, fragt SealKeeper beim ersten Scannen einer Box, welcher importierte Eintrag darin ist. <a href="zwilling-app-eingestellt.html">Mehr zur Einstellung der ZWILLING-App</a>.</p>
    <h2>Erinnerungen</h2>
    <p>Sie wählen jedes Erinnerungsdatum selbst; SealKeeper schätzt nie, wie lange Lebensmittel haltbar sind. Am Morgen dieses Datums kommt eine Mitteilung (eine pro Tag, egal wie viele Einträge). Ein- und ausschalten unter <b>Mehr</b> und in den iPhone-Einstellungen › Mitteilungen.</p>
    <h2>Kamera oder NFC funktionieren nicht</h2>
    <p>Prüfen Sie Einstellungen › SealKeeper › Kamera. iPhone 8 und iPhone X können nicht live scannen: SealKeeper bietet dann an, den Code aus einem Foto zu lesen. NFC-Aufkleber werden gelesen, indem Sie die Oberkante des iPhones an den Aufkleber halten.</p>
    <h2>Mit dem Haushalt teilen und sichern</h2>
    <p>Unter <b>Mehr</b> › <b>Liste sichern oder senden</b> entsteht eine Datei. Bewahren Sie sie in Dateien oder iCloud Drive als Sicherung auf, oder senden Sie sie an jemanden im Haushalt: In dessen SealKeeper geöffnet, kommen Ihre Einträge zu seinen hinzu. Beim Zusammenführen wird nichts gelöscht.</p>
    <h2>Was bietet Pro?</h2>
    <p>Ein einmaliger Kauf: druckbare Bögen mit 21 QR-Etiketten für jeden Behälter (gefrierfeste Etiketten verwenden oder mit Klebeband abdecken), Export als Tabelle und eigene Lagerorte wie Keller oder zweite Truhe. Alles andere ist kostenlos.</p>
    <h2>Sprachen</h2>
    <p>Deutsch, Englisch, Französisch, Italienisch, Spanisch und Portugiesisch, je nach iPhone-Sprache (oder unter <b>Mehr</b> wählbar).</p>'''

ZW_EN = f'''    <h1>The ZWILLING app is ending: how to keep using your Fresh &amp; Save boxes</h1>
    <p class="date">Updated 10 December 2026</p>
    <p class="lead">ZWILLING is discontinuing its app on 31 December 2026. Your FRESH &amp; SAVE boxes, bags and vacuum pump keep working, but from January the app can no longer track what's inside them. Here is what changes, how to save your list now, and your options.</p>
    <h2>What stops on 31 December</h2>
    <p>According to <a href="{ZW_FAQ_EN}">ZWILLING's own FAQ</a>, from January 2027 the app can't be downloaded or opened, even offline. Storage tracking, saved boxes, expiry notifications and shopping lists end, and scanning a box's QR or NFC code no longer opens the app. Your zwilling.com account and the products' warranty are not affected.</p>
    <h2>Save your list now (before 31 December)</h2>
    <p>The latest version of the ZWILLING app can export your data: open the <b>Du</b> tab and tap <b>F&amp;S-Daten exportieren</b> (export F&amp;S data). It creates a JSON file with all your data and a CSV file with your entries. Save both to Files, iCloud Drive or your email. If you can't export, take screenshots of each storage list.</p>
    <h2>Your boxes still have their codes</h2>
    <p>Each FRESH &amp; SAVE box and bag carries its own QR code with a unique ID, and that code keeps working as an identifier after the app is gone: any app that reads QR codes can use it. Only the link to ZWILLING's app stops.</p>
    <h2>Your options</h2>
    <ul>
      <li><b>Paper:</b> a freezer-safe label and a waterproof pen with the contents and date. Simple and reliable.</li>
      <li><b>Android:</b> <a href="https://rezonlife.com/en/frischling/umstieg/">Frischling</a> (an independent app, Android first) says it reads Fresh &amp; Save codes.</li>
      <li><b>iPhone:</b> SealKeeper (this site) scans the QR and NFC codes on your boxes and bags, imports the file the ZWILLING app exports (or your screenshots), and reminds you on dates you choose. It's free, with no account and no tracking; a one-time Pro adds printable QR labels for any container.</li>
    </ul>
    <p>SealKeeper is an independent app and is not affiliated with, endorsed by or connected to ZWILLING J.A. Henckels AG. ZWILLING and FRESH &amp; SAVE are trademarks of their owner, named here only to say which containers SealKeeper works with.</p>'''

ZW_DE = f'''    <h1>ZWILLING-App eingestellt: So nutzen Sie Ihre Fresh &amp; Save Boxen weiter</h1>
    <p class="date">Stand: 10. Dezember 2026</p>
    <p class="lead">ZWILLING stellt seine App am 31. Dezember 2026 ein. Ihre FRESH &amp; SAVE Boxen, Beutel und die Vakuumpumpe funktionieren weiter, aber ab Januar kann die App nicht mehr festhalten, was darin ist. Was sich ändert, wie Sie Ihre Liste jetzt sichern und welche Möglichkeiten es gibt.</p>
    <h2>Was am 31. Dezember endet</h2>
    <p>Laut <a href="{ZW_FAQ_DE}">ZWILLINGs eigenen FAQ</a> lässt sich die App ab Januar 2027 weder laden noch öffnen, auch nicht offline. Vorratsübersicht, gespeicherte Boxen, Erinnerungen und Einkaufslisten entfallen, und das Scannen eines QR- oder NFC-Codes führt nicht mehr zur App. Ihr zwilling.com-Konto und die Garantie der Produkte sind nicht betroffen.</p>
    <h2>Liste jetzt sichern (vor dem 31. Dezember)</h2>
    <p>Die neueste Version der ZWILLING-App kann Ihre Daten exportieren: Tab <b>Du</b> öffnen und auf <b>F&amp;S-Daten exportieren</b> tippen. Es entstehen eine JSON-Datei mit allen Daten und eine CSV-Datei mit Ihren Einträgen. Speichern Sie beide in Dateien, iCloud Drive oder per E-Mail. Falls der Export nicht klappt, machen Sie Screenshots jeder Liste.</p>
    <h2>Ihre Boxen behalten ihre Codes</h2>
    <p>Jede FRESH &amp; SAVE Box und jeder Beutel trägt einen eigenen QR-Code mit einer eindeutigen Kennung. Dieser Code bleibt auch ohne die App als Kennung nutzbar: Jede App, die QR-Codes liest, kann ihn verwenden. Nur die Verbindung zur ZWILLING-App endet.</p>
    <h2>Ihre Möglichkeiten</h2>
    <ul>
      <li><b>Papier:</b> ein gefrierfestes Etikett und ein wasserfester Stift mit Inhalt und Datum. Einfach und zuverlässig.</li>
      <li><b>Android:</b> <a href="https://rezonlife.com/frischling/umstieg/">Frischling</a> (eine unabhängige App, zuerst für Android) liest nach eigenen Angaben Fresh &amp; Save Codes.</li>
      <li><b>iPhone:</b> SealKeeper (diese Seite) scannt die QR- und NFC-Codes Ihrer Boxen und Beutel, übernimmt die von der ZWILLING-App exportierte Datei (oder Ihre Screenshots) und erinnert Sie an selbst gewählten Tagen. Kostenlos, ohne Konto und ohne Tracking; ein einmaliges Pro ergänzt druckbare QR-Etiketten für jeden Behälter.</li>
    </ul>
    <p>SealKeeper ist eine unabhängige App und steht in keiner Verbindung zur ZWILLING J.A. Henckels AG, wird von ihr weder unterstützt noch empfohlen. ZWILLING und FRESH &amp; SAVE sind Marken ihres Inhabers und werden hier nur genannt, um zu sagen, mit welchen Behältern SealKeeper funktioniert.</p>'''

PRIV_EN = f'''    <h1>Privacy</h1>
    <p class="date">Last updated 3 December 2026</p>
    <p>SealKeeper collects no data. It has no account, no analytics, no advertising and no tracking, and it doesn't connect to any server of ours.</p>
    <ul>
      <li>Your list (contents, dates, places, notes), shopping list and settings are stored only on your iPhone, in the app's own files, which are included in your iPhone's normal backups. Deleting the app deletes them.</li>
      <li>The camera is used only to read a QR code while the scanner is open; no photos are taken or kept. NFC is used only to read a sticker you hold to the iPhone.</li>
      <li>Screenshots you import are read on your iPhone (Apple's on-device text recognition) and never leave it.</li>
      <li>Files you export or send (backups, spreadsheets, label sheets) go only where you choose in the share sheet.</li>
      <li>Reminders are local notifications scheduled on your iPhone.</li>
      <li>The optional Pro purchase is handled entirely by Apple. We receive no payment or personal details.</li>
    </ul>
    <p>Questions: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>'''

PRIV_DE = f'''    <h1>Datenschutz</h1>
    <p class="date">Stand: 3. Dezember 2026</p>
    <p>SealKeeper erhebt keine Daten. Es gibt kein Konto, keine Analyse, keine Werbung und kein Tracking, und die App verbindet sich mit keinem Server von uns.</p>
    <ul>
      <li>Ihre Liste (Inhalte, Daten, Orte, Notizen), die Einkaufsliste und die Einstellungen werden nur auf Ihrem iPhone gespeichert, in den eigenen Dateien der App, die in den normalen iPhone-Sicherungen enthalten sind. Wird die App gelöscht, werden sie mitgelöscht.</li>
      <li>Die Kamera wird nur genutzt, um bei geöffnetem Scanner einen QR-Code zu lesen; es werden keine Fotos aufgenommen oder gespeichert. NFC dient nur dazu, einen Aufkleber zu lesen, an den Sie das iPhone halten.</li>
      <li>Importierte Screenshots werden auf Ihrem iPhone gelesen (Apples Texterkennung auf dem Gerät) und verlassen es nicht.</li>
      <li>Dateien, die Sie exportieren oder senden (Sicherungen, Tabellen, Etikettenbögen), gehen nur dorthin, wo Sie es im Teilen-Menü wählen.</li>
      <li>Erinnerungen sind lokale Mitteilungen, die auf Ihrem iPhone geplant werden.</li>
      <li>Der optionale Pro-Kauf wird vollständig von Apple abgewickelt. Wir erhalten keine Zahlungs- oder persönlichen Daten.</li>
    </ul>
    <p>Fragen: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>'''

files = {
    'index.html': page('en', 'index.html', 'SealKeeper: support', 'SealKeeper for iPhone: scan the QR or NFC code on vacuum boxes and bags, record what is inside, get reminded. Help and contact.', SUPPORT_EN, NAV_EN),
    'zwilling-app-alternative.html': page('en', 'zwilling-app-alternative.html', 'ZWILLING app discontinued: keep using your Fresh & Save boxes', 'The ZWILLING app ends on 31 December 2026. How to export your Fresh & Save list now, what keeps working, and the alternatives for iPhone and Android.', ZW_EN, NAV_EN),
    'privacy.html': page('en', 'privacy.html', 'SealKeeper: privacy', 'SealKeeper collects no data: no account, no analytics, no tracking.', PRIV_EN, NAV_EN),
    'de/index.html': page('de', 'de/index.html', 'SealKeeper: Hilfe', 'SealKeeper fürs iPhone: QR- oder NFC-Code auf Vakuumboxen und Beuteln scannen, Inhalt festhalten, erinnert werden. Hilfe und Kontakt.', SUPPORT_DE, NAV_DE),
    'de/zwilling-app-eingestellt.html': page('de', 'de/zwilling-app-eingestellt.html', 'ZWILLING-App eingestellt: Fresh & Save Boxen weiter nutzen', 'Die ZWILLING-App wird am 31. Dezember 2026 eingestellt. So exportieren Sie jetzt Ihre Fresh & Save Liste, was weiter funktioniert und welche Alternativen es für iPhone und Android gibt.', ZW_DE, NAV_DE),
    'de/datenschutz.html': page('de', 'de/datenschutz.html', 'SealKeeper: Datenschutz', 'SealKeeper erhebt keine Daten: kein Konto, keine Analyse, kein Tracking.', PRIV_DE, NAV_DE),
}
for name, html in files.items():
    os.makedirs(os.path.dirname(name) or '.', exist_ok=True)
    io.open(name, 'w', encoding='utf-8', newline='\n').write(html)
print('wrote', len(files), 'pages')

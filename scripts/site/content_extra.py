"""Extra Swedish copy for the pages that carry the site's search demand.

Each entry adds one worked example (inserted as the second section) and a few questions people
actually search for (appended to the FAQ). Kept apart from the content_*.py files so the original
copy stays easy to diff. Applied in content.py. {{link:page-id}} works here too.
"""

EXTRA_SV = {
    "redact": {
        "section": {"h2": "Exempel: ett personnummer som står på flera sidor", "ul": [
            "Ett kontoutdrag nämner samma personnummer på sidorna 1, 3 och 7.",
            "Du söker efter numret och Retypee markerar alla tre träffarna. Sök även utan bindestreck om numret kan stå på två sätt.",
            "Efter att du har censurerat och laddat ner filen ger Ctrl+F (Cmd+F på Mac) noll träffar på numret. Det är så du kontrollerar att det verkligen är borta.",
            "Gör samma sak med namn, adresser och kontonummer innan du skickar filen vidare."]},
        "faq": [
            ("Hur censurerar jag en PDF så att ingen kan läsa texten?",
             "Använd ett verktyg som tar bort texten ur filen, inte bara lägger en svart ruta ovanpå. Rita rutan här, censurera och ladda ner. Sök sedan i den nya filen efter ordet för att se att det inte finns kvar."),
            ("Vad är skillnaden mellan att censurera och att lägga en svart ruta?",
             "En svart ruta är ett eget lager ovanpå sidan, och texten under den går ofta att markera och kopiera. Att censurera på riktigt tar bort själva texten och bildpunkterna under rutan."),
        ],
    },
    "remove-annots": {
        "section": {"h2": "Exempel: en PDF som gått runt på jobbet", "ul": [
            "Filen har tre markeringar, två anteckningar från kollegor och en frihandsritning.",
            "Retypee räknar kommentarerna och visar antalet per sort.",
            "Du vill behålla markeringarna men inte kollegornas anteckningar, så du avmarkerar Markeringar och låter resten vara kryssat.",
            "Den nya filen har kvar dina markeringar. Anteckningarna och ritningen är borta."]},
        "faq": [
            ("Syns kommentarerna för den som får min PDF?",
             "Ja. De flesta PDF-läsare visar kommentarer och anteckningar som finns i filen. Ta bort dem innan du delar filen om de inte ska synas."),
            ("Hur tar jag bort markeringar i en PDF?",
             "Öppna filen här, kryssa i Markeringar och klicka på Ta bort. Vill du behålla andra sorter, till exempel anteckningar, avmarkerar du dem."),
        ],
    },
    "booklet": {
        "section": {"h2": "Exempel: ett häfte på 8 sidor", "p": [
            "Åtta sidor blir två ark, med fyra sidor på varje ark (två på framsidan och två på baksidan). Så här läggs sidorna:"],
            "ul": [
                "Ark 1, framsida: sidorna 8 och 1. Baksida: sidorna 2 och 7.",
                "Ark 2, framsida: sidorna 6 och 3. Baksida: sidorna 4 och 5.",
                "Vik båda arken på mitten och lägg ark 1 utanpå ark 2. Sidorna ligger nu i läsordning, från 1 till 8."]},
        "faq": [
            ("Hur skriver jag ut en PDF som häfte?",
             "Skapa häftet här och skriv ut den nya filen dubbelsidigt med vändning på kortsidan, i verklig storlek. Vik arken på mitten och lägg dem i varandra."),
            ("Hur många sidor kan ett häfte ha?",
             "Så många du vill, men antalet fylls ut till ett tal som går att dela med fyra. Ju fler sidor, desto tjockare blir häftet när arken ligger i varandra, så för mycket långa dokument kan det vara bättre att dela upp dem i flera häften."),
        ],
    },
    "ocr": {
        "section": {"h2": "Är din PDF skannad? Så kollar du", "ul": [
            "Öppna filen i din PDF-läsare och försök markera en mening med musen.",
            "Går det inte att markera något, eller markeras hela sidan som en bild, är sidan skannad och behöver OCR.",
            "Går det att markera och söka med Ctrl+F (Cmd+F på Mac) har filen redan text. Då behövs ingen OCR."]},
        "faq": [
            ("Hur vet jag om min PDF behöver OCR?",
             "Försök markera eller söka efter ett ord. Går det inte, är sidan en bild av text och OCR gör den sökbar."),
            ("Kan jag göra OCR på en PDF gratis utan att ladda upp den?",
             "Ja. Läsningen sker i din webbläsare och ditt dokument lämnar aldrig datorn. Bara OCR-motorn och språkfilen hämtas första gången."),
        ],
    },
    "sign": {
        "section": {"h2": "Tips för en snygg signatur", "ul": [
            "Rita med jämn hand och zooma in så att linjerna blir släta.",
            "Gör signaturen ungefär lika stor som en vanlig namnteckning på papper, så ser den naturlig ut på sidan.",
            "Spara en kopia av originalet utan signatur, ifall du behöver göra om det.",
            "Har dokumentet flera signaturrader, placera en signatur i taget och kontrollera sidan innan du laddar ner."]},
        "faq": [
            ("Hur signerar jag en PDF på mobilen?",
             "Öppna sidan i mobilens webbläsare, välj filen, rita signaturen med fingret och dra den på plats. Ladda ner den signerade filen."),
            ("Hur signerar jag en PDF utan att skriva ut den?",
             "Skapa en namnteckning här och placera den direkt på sidan. Du behöver varken skriva ut, signera för hand eller skanna in dokumentet."),
        ],
    },
    "compress": {
        "section": {"h2": "Få under mejlets storleksgräns", "ul": [
            "Många mejltjänster begränsar bilagor till ungefär 20 till 25 MB. Kontrollera gränsen hos din mottagare.",
            "Börja med nivån Bästa kvalitet och se hur mycket du sparar.",
            "Blir filen fortfarande för stor, välj Minsta fil. Bilderna blir då mindre skarpa.",
            "Räcker det ändå inte kan du dela upp dokumentet med {{link:split}} och skicka det i flera delar."]},
        "faq": [
            ("Hur gör jag en PDF mindre för att skicka den i mejl?",
             "Öppna filen här, välj en nivå och komprimera. Du ser storleken före och efter. Skannade dokument och filer med stora foton blir mest mindre."),
            ("Går det att få en PDF under en viss storlek, till exempel 2 MB?",
             "Det beror på innehållet. En fil med många stora bilder kan krympa mycket, medan en fil som mest är text redan är liten. Prova Minsta fil och kontrollera storleken efteråt."),
        ],
    },
    "home": {
        "faq": [
            ("Hur redigerar jag en PDF gratis?",
             "Släpp filen på sidan, klicka på en textrad och skriv. Ladda sedan ner den ändrade PDF-filen. Det är gratis, kräver inget konto och filen laddas aldrig upp."),
            ("Kan jag ändra text i en PDF utan Acrobat?",
             "Ja. Retypee ändrar texten direkt i webbläsaren, så du behöver inget program installerat och ingen prenumeration."),
        ],
    },
}


def apply(content):
    """Merge EXTRA_SV into the content dict in place: the example goes second, the questions last."""
    for pid, extra in EXTRA_SV.items():
        sv = content[pid]["sv"]
        if "section" in extra:
            sv["sections"] = [sv["sections"][0], extra["section"], *sv["sections"][1:]]
        if "faq" in extra:
            sv["faq"] = [*sv["faq"], *extra["faq"]]

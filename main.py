import random
from pathlib import Path
import streamlit as st

st.set_page_config(
    page_title="Gabelstapler - Variante 3", page_icon="🚜", layout="centered"
)

BASE_DIR = Path(__file__).parent

# Данные викторины для Варианта 3
QUESTIONS = [
    {
        "question": "1. Was tun Sie, wenn die Kontrolllampe für den Öldruck während der Fahrt ständig aufleuchtet?",
        "choices": [
            "a) Sicherheitsingenieur verständigen;",
            "b) Bis zum Dienstschluss weiterarbeiten, dann eine Werkstatt benachrichtigen;",
            "c) Notwendige Reparatur provisorisch selbst durchführen und die anliegenden Aufträge erledigen;",
            "d) Fahrzeug stillsetzen und Werkstatt verständigen;",
            "e) Ohne Bedenken weiterfahren.",
        ],
        "correct": ["d) Fahrzeug stillsetzen und Werkstatt verständigen;"],
    },
    {
        "question": "2. In welchen der hier in Bildern dargestellten Situationen ist der Gabelstapler falsch geparkt?",
        "image": "v3_q2_geparkt.jpg",
        "choices": ["a) a)", "b) b)", "c) c)", "d) d)"],
        "correct": ["a) a)", "b) b)", "c) c)"],
    },
    {
        "question": "3. Welche Aussagen über Schalt- bzw. Zündschlüssel sind richtig?",
        "choices": [
            "a) Durch sie wird gewährleistet, dass Unbefugte den Gabelstapler nicht benutzen können;",
            "b) Sie sind vor Verlassen des Gabelstaplers abzuziehen;",
            "c) Sie sind sicher zu verwahren;",
            "d) Der Schalt- bzw. Zündschlüssel muss grundsätzlich stecken bleiben.",
        ],
        "correct": [
            "a) Durch sie wird gewährleistet, dass Unbefugte den Gabelstapler nicht benutzen können;",
            "b) Sie sind vor Verlassen des Gabelstaplers abzuziehen;",
            "c) Sie sind sicher zu verwahren;",
        ],
    },
    {
        "question": "4. Das Umkippen des Gabelstaplers gehört zu den häufigsten Unfallursachen mit Todesfolge beim Umgang mit Gabelstaplern. Welche Verhaltensweisen können zu diesen Unfällen führen?",
        "choices": [
            "a) Fahren mit zurückgeneigtem Hubgerüst;",
            "b) Zu schnelles Kurvenfahren;",
            "c) Fahren mit zu hoch angehobener Last;",
            "d) Möglichst großen Kurvenradius fahren;",
            "e) Wenden auf geneigter Fahrbahn.",
        ],
        "correct": [
            "b) Zu schnelles Kurvenfahren;",
            "c) Fahren mit zu hoch angehobener Last;",
            "e) Wenden auf geneigter Fahrbahn.",
        ],
    },
    {
        "question": "5. Wie groß ist das zulässige Lenkungsspiel bzw. zulässige Spiel am Hebel?",
        "image": "v3_q5_lenkung.jpg",
        "choices": [
            "a) Eine Hand breit;",
            "b) Ca. Zwei Finger breit;",
            "c) Maximal 15 cm;",
            "d) Bis höchstens 10 cm;",
            "e) Eine halbe Lenkradumdrehung.",
        ],
        "correct": ["b) Ca. Zwei Finger breit;"],
    },
    {
        "question": "6. Welche Folgen hat ein zu geringer Reifendruck (siehe Abbildung) bei luftgefüllten Reifen?",
        "image": "v3_q6_reifen.jpg",
        "choices": [
            "a) Die Lebensdauer des Reifens verringert sich;",
            "b) Überhitzung des Reifens;",
            "c) Gefährdung der Standsicherheit;",
            "d) Geringere Profilabnutzung;",
            "e) Bessere Kurvenlage.",
        ],
        "correct": [
            "a) Die Lebensdauer des Reifens verringert sich;",
            "b) Überhitzung des Reifens;",
            "c) Gefährdung der Standsicherheit;",
        ],
    },
    {
        "question": "7. Was bedeutet dieses Warnzeichen?",
        "image": "v3_q7_ex.jpg",
        "choices": [
            "a) Nur Exportgüter transportieren;",
            "b) Explosiver Gabelstapler;",
            "c) Warnung vor explosionsfähiger Atmosphäre;",
            "d) Verbot für externes Fahrpersonal;",
            "e) Keine leeren Flaschen wegwerfen (Ex und hopp).",
        ],
        "correct": ["c) Warnung vor explosionsfähiger Atmosphäre;"],
    },
    {
        "question": "8. Was ist beim Transportieren von Flüssigkeiten besonders zu beachten?",
        "choices": [
            "a) In Kurven verschiebt sich der Lastschwerpunkt nach außen;",
            "b) Beim Bremsen wandert der Lastschwerpunkt nach vorne;",
            "c) Es ist nichts zu beachten, weil sich Flüssigkeiten wie feste Körper verhalten;",
            "d) Es dürfen nicht mehr als 500 l transportiert werden.",
        ],
        "correct": [
            "a) In Kurven verschiebt sich der Lastschwerpunkt nach außen;",
            "b) Beim Bremsen wandert der Lastschwerpunkt nach vorne;",
        ],
    },
    {
        "question": "9. Was ist bei einer Nutzung von \"Gabelschuhen\" zu beachten?",
        "image": "v3_q9_gabelschuhe.jpg",
        "choices": [
            "a) Sie werden benutzt, wenn der Schwerpunkt der Last nicht ausreichend tief unterfahren werden kann;",
            "b) Der Lastarm verlängert sich;",
            "c) Die Resttragfähigkeit des Gabelstaplers darf nicht überschritten werden;",
            "d) Es ist nichts besonderes zu beachten;",
            "e) Die Tragfähigkeit des Gabelstaplers erhöht sich.",
        ],
        "correct": [
            "a) Sie werden benutzt, wenn der Schwerpunkt der Last nicht ausreichend tief unterfahren werden kann;",
            "b) Der Lastarm verlängert sich;",
            "c) Die Resttragfähigkeit des Gabelstaplers darf nicht überschritten werden;",
        ],
    },
    {
        "question": "10. Dürfen mit Gabelstaplern hängende Lasten transportiert werden?",
        "choices": [
            "a) Ja, auf eigene Gefahr;",
            "b) Nein;",
            "c) Ja, wenn der Meister vorher schriftlich unterrichtet wurde;",
            "d) Ja, wenn dies als bestimmungsgemäße Verwendung vorgesehen ist.",
        ],
        "correct": [
            "d) Ja, wenn dies als bestimmungsgemäße Verwendung vorgesehen ist."
        ],
    },
    {
        "question": "11. Was sollte zum Schutz des Fahrers am Gabelstapler angebracht sein, wenn Güter herabfallen können (Hubhöhe 4,5 m)?",
        "choices": [
            "a) Eine nach UVV vorgeschriebene Arbeitsbühne;",
            "b) Ein Notschalter zum Abstellen des Motors;",
            "c) Ein ergonomisch gestalteter Schwingsitz;",
            "d) Ein Lastschutzgitter;",
            "e) Ein Fahrerschutzdach.",
        ],
        "correct": ["d) Ein Lastschutzgitter;", "e) Ein Fahrerschutzdach."],
    },
    {
        "question": "12. Wann dürfen Personen mit dem Lastaufnahmemittel auf- und abwärts befördert werden?",
        "choices": [
            "a) Wenn an der Gabel eine gesicherte Arbeitsbühne angebracht ist;",
            "b) Wenn auf den Gabelzinken eine Gitterbox fest verschraubt ist;",
            "c) Wenn die Person nicht höher als 1,5 m angehoben wird;",
            "d) Wenn auf der Gabel eine rutschsichere Platte angebracht ist;",
            "e) Wenn keine Leiter vorhanden ist und die Person durch Gurte gesichert wurde.",
        ],
        "correct": [
            "a) Wenn an der Gabel eine gesicherte Arbeitsbühne angebracht ist;"
        ],
    },
    {
        "question": "13. Welche Bedeutung hat dieses Zeichen?",
        "image": "v3_q13_zeichen.jpg",
        "choices": [
            "a) Warnung vor Flurförderzeugen;",
            "b) Durchfahrt für Gabelstapler verboten;",
            "c) Gabelstaplerüberweg;",
            "d) Dieser Weg darf nur mit Gabelstaplern befahren werden;",
            "e) Nur Frontgabelstapler zugelassen.",
        ],
        "correct": ["a) Warnung vor Flurförderzeugen;"],
    },
    {
        "question": "14. Woran kann es liegen, dass die Paletten herunterfallen?",
        "image": "v3_q14_paletten.jpg",
        "choices": [
            "a) Gabelzinken zu schnell abgesenkt;",
            "b) Paletten nicht gesichert, Last zu hoch, Hubgerüst senkrecht;",
            "c) Zu schnell vorwärts gefahren;",
            "d) Es liegen keine Fehler vor;",
            "e) Plötzliches Abbremsen aus voller Fahrt.",
        ],
        "correct": [
            "b) Paletten nicht gesichert, Last zu hoch, Hubgerüst senkrecht;",
            "e) Plötzliches Abbremsen aus voller Fahrt.",
        ],
    },
    {
        "question": "15. Der Fahrer ist für die Verkehrssicherheit / Betriebssicherheit seines Fahrzeuges verantwortlich. Wie oft hat er sich hiervon zu überzeugen?",
        "choices": [
            "a) Wöchentlich zweimal;",
            "b) Wenn während des Betriebes der Verdacht besteht, dass etwas nicht in Ordnung ist;",
            "c) Täglich bei Dienstantritt;",
            "d) Der Fahrer ist nicht verantwortlich;",
            "e) Einmal im Monat.",
        ],
        "correct": [
            "b) Wenn während des Betriebes der Verdacht besteht, dass etwas nicht in Ordnung ist;",
            "c) Täglich bei Dienstantritt;",
        ],
    },
    {
        "question": "16. Was gehört zur Ausrüstung eines Gabelstaplerfahrers?",
        "choices": [
            "a) Brillenetuis;",
            "b) Nierengurt;",
            "c) Spanngurte;",
            "d) Persönliche Schutzausrüstung wie Sicherheitsschuhe etc.",
        ],
        "correct": [
            "d) Persönliche Schutzausrüstung wie Sicherheitsschuhe etc."
        ],
    },
    {
        "question": "17. Welches dieser Zeichen hat die Bedeutung: \"Halt, Zutritt verboten\"?",
        "image": "v3_q17_halt.jpg",
        "choices": ["a) a)", "b) b)", "c) c)", "d) d)"],
        "correct": ["a) a)"],
    },
    {
        "question": "18. Ist der Fahrer während des Transportes für sein Ladegut verantwortlich?",
        "choices": [
            "a) Verantwortlich sind nur die Vorgesetzten;",
            "b) Nein;",
            "c) Nur, wenn ihn der auftraggebende Meister ausdrücklich darauf hingewiesen hat;",
            "d) Verantwortlich ist nur der Disponent;",
            "e) Ja, er hat die Pflicht den Transport von schlecht verladenem oder zu schwerem Gut abzulehnen.",
        ],
        "correct": [
            "e) Ja, er hat die Pflicht den Transport von schlecht verladenem oder zu schwerem Gut abzulehnen."
        ],
    },
    {
        "question": "19. Was ist bei Kurvenfahrten zu beachten?",
        "choices": [
            "a) Bei Leerfahrten kann die Kurve schneller durchfahren werden;",
            "b) Beim Fahren mit Last besteht eine höhere Umsturzgefahr als bei Leerfahrten;",
            "c) Beim Fahren ohne Last besteht eine höhere Umsturzgefahr als beim Fahren mit Last;",
            "d) Kurven sind in einem möglichst großen Bogen zu durchfahren;",
            "e) Es treten gefährliche Fliehkräfte auf, so dass die Last von den Gabeln rutschen kann.",
        ],
        "correct": [
            "c) Beim Fahren ohne Last besteht eine höhere Umsturzgefahr als beim Fahren mit Last;",
            "d) Kurven sind in einem möglichst großen Bogen zu durchfahren;",
            "e) Es treten gefährliche Fliehkräfte auf, so dass die Last von den Gabeln rutschen kann.",
        ],
    },
    {
        "question": "20. Worauf ist zu achten, wenn Deichselgeräte in Aufzügen befördert werden?",
        "choices": [
            "a) Dass das Gerät mit Bremsklötzen gesichert ist;",
            "b) Dass ein Sicherheitsabstand zu den Schachtwänden besteht und außerdem die Deichsel in oberer Bremsstellung steht;",
            "c) Es muss nichts beachtet werden;",
            "d) Es wird ein Beifahrer benötigt;",
            "e) Das Deichselgerät muss ein Fahrerschutzdach besitzen.",
        ],
        "correct": [
            "b) Dass ein Sicherheitsabstand zu den Schachtwänden besteht und außerdem die Deichsel in oberer Bremsstellung steht;"
        ],
    },
]

# Перемешивание вопросов при первой загрузке
if "quiz_data" not in st.session_state:
    shuffled_questions = QUESTIONS.copy()
    random.shuffle(shuffled_questions)
    st.session_state.quiz_data = shuffled_questions

if "current_index" not in st.session_state:
    st.session_state.current_index = 0
if "score" not in st.session_state:
    st.session_state.score = 0
if "submitted" not in st.session_state:
    st.session_state.submitted = False

st.title("🚜 Gabelstapler Prüfung - Variante 3")

total_q = len(st.session_state.quiz_data)
curr_i = st.session_state.current_index

if curr_i < total_q:
    q_data = st.session_state.quiz_data[curr_i]
    st.caption(f"Frage {curr_i + 1} von {total_q}")
    st.subheader(q_data["question"])

    if "image" in q_data:
        file_name = q_data["image"]
        img_path = BASE_DIR / file_name

        if img_path.is_file():
            st.image(str(img_path), use_container_width=True)
        else:
            st.error(
                f"⚠️ Изображение `{file_name}` не найдено в папке приложения ({BASE_DIR})."
            )

    is_multiselect = len(q_data["correct"]) > 1

    if is_multiselect:
        st.info("💡 Hinweis: Mehrere Antworten können richtig sein.")
        user_choices = []
        for choice in q_data["choices"]:
            if st.checkbox(choice, key=f"q_{curr_i}_{choice}"):
                user_choices.append(choice)
    else:
        user_selection = st.radio(
            "Wählen Sie eine Antwort:",
            q_data["choices"],
            index=None,
            key=f"q_{curr_i}_radio",
        )
        user_choices = [user_selection] if user_selection else []

    if not st.session_state.submitted:
        if st.button("Antworten", type="primary"):
            if not user_choices:
                st.warning("Bitte wählen Sie mindestens eine Antwort aus.")
            else:
                st.session_state.submitted = True
                if sorted(user_choices) == sorted(q_data["correct"]):
                    st.session_state.score += 1
                st.rerun()
    else:
        if sorted(user_choices) == sorted(q_data["correct"]):
            st.success("🟢 Richtig!")
        else:
            st.error("🔴 Falsch!")
            st.write("**Richtige Antwort(en):**")
            for ans in q_data["correct"]:
                st.write(f"- {ans}")

        if st.button("Nächste Frage ➡️"):
            st.session_state.current_index += 1
            st.session_state.submitted = False
            st.rerun()
else:
    st.balloons()
    st.success("🎉 Test abgeschlossen!")
    st.write(f"### Ihr Ergebnis: **{st.session_state.score} / {total_q}**")

    if st.button("Test neustarten"):
        shuffled_questions = QUESTIONS.copy()
        random.shuffle(shuffled_questions)
        st.session_state.quiz_data = shuffled_questions
        st.session_state.current_index = 0
        st.session_state.score = 0
        st.session_state.submitted = False
        st.rerun()

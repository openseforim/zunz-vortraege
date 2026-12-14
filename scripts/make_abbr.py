"""data/abbreviations.json: Zunz's short references and abbreviations, the English short forms that the translation
uses, and what each one is. The table is kept here by hand and grows chapter by chapter (now: chapter 1).
basis: 'certain' (a standard work or a form that the text itself explains), 'probable' (the editor's
identification, not yet checked against a catalogue), 'guess'.

    py -3.13 -I scripts/make_abbr.py"""
import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
C, P, G = "certain", "probable", "guess"
T = [
 # general
 ("general", "f.", "(leaf and side); fol.", "folium: a leaf of a printed book or manuscript. The English gives the leaf with its side or column and no word (Megillah 29b; *Yalkut*, Psalms 94b); \"fol.\" stands only before a bare leaf number", C, []),
 ("general", "S.", "p.", "Seite: page", C, []),
 ("general", "c.; Cap.", "ch.; 5:1", "caput, Capitel: chapter. For the Mishnah, the Tosefta and the Jerusalem Talmud the English gives chapter and section with a colon (Megillah 1:1)", C, []),
 ("general", "§", "§", "section; in the Jerusalem Talmud the halakhah of a chapter", C, []),
 ("general", "Col.", "col.", "column (of the editions of Sifra and Sifrei that Zunz used)", C, []),
 ("general", "Anm.", "note", "Anmerkung: note", C, []),
 ("general", "s.", "see", "siehe", C, []),
 ("general", "vgl.; vergl.", "cf.", "vergleiche: compare", C, []),
 ("general", "ib.", "ibid.", "ibidem: in the same place", C, []),
 ("general", "l. l.; a. a. O.", "loc. cit.", "loco laudato; am angeführten Orte: in the work cited before", C, []),
 ("general", "l.", "read", "lies: read (a correction of the author)", C, []),
 ("general", "f. … l.", "for … read", "für … lies: in the numbered notes, another wording for the words at the call", C, []),
 ("general", "d. i.", "that is", "das ist", C, []),
 ("general", "z. B.", "for example", "zum Beispiel", C, []),
 ("general", "Anf.", "beginning", "Anfang", C, []),
 ("general", "Ende", "end", "", C, []),
 ("general", "oben; unten", "top, bottom; above, below", "of a leaf: top or bottom; of the book: above or below", C, []),
 ("general", "Mitte", "middle", "", C, []),
 ("general", "ed.; Ed.", "ed.", "edition", C, []),
 ("general", "ms.", "ms.", "manuscript", C, []),
 ("general", "Th.; B.", "part; vol.", "Theil, Band", C, []),
 ("general", "A.", "CE", "Anno: the year (of the common era)", C, []),
 ("general", "v. Chr.", "BCE", "vor Christus", C, []),
 ("general", "R.", "R.", "Rabbi", C, []),
 ("general", "j.", "Jerusalem Talmud,", "jerusalemisch: the Jerusalem Talmud; a tractate with no letter is the Babylonian Talmud", C, []),
 ("general", "Tr.", "tractate", "Tractat (of the minor tractates)", C, []),
 ("general", "Tos.; Tosaf.", "Tosafot", "the Tosafot on a tractate of the Babylonian Talmud", C, []),
 ("general", "Targ.", "Targum", "the Aramaic translation of a biblical book", C, []),
 ("general", "Midr.", "Midrash", "", C, []),
 ("general", "H.", "Hilkhot", "Hilchoth: a treatise of Maimonides' Mishneh Torah", C, []),
 # bible
 ("bible", "Gen.; Ex.; Levit.; Num.; Deut., Deuter., Deuteron.", "Gen; Exod; Lev; Num; Deut", "the five books of Moses", C, []),
 ("bible", "Jud.", "Judg", "Judges", P, []),
 ("bible", "II. Reg.", "2 Kgs", "2 Kings", C, []),
 ("bible", "Jes.", "Isa", "Isaiah", C, []),
 ("bible", "Ezech.", "Ezek", "Ezekiel", C, []),
 ("bible", "Ps.", "Ps", "Psalms", C, []),
 ("bible", "Dan.", "Dan", "Daniel", C, []),
 ("bible", "Esra; Nehem.", "Ezra; Neh", "Ezra, Nehemiah", C, []),
 ("bible", "Chronik; II. Chron.", "Chronicles; 2 Chr", "Chronicles", C, []),
 ("bible", "1. Maccab.; II. Macc.", "1 Macc; 2 Macc", "the books of Maccabees", C, []),
 ("bible", "Lucas; Joh.; Apostelgeschichte, Apostelgesch.; I. Cor.", "Luke; John; Acts; 1 Cor", "books of the New Testament", C, []),
 # rabbinic
 ("rabbinic", "Mischna", "Mishnah", "cited by tractate, chapter and section", C, []),
 ("rabbinic", "Tosefta", "Tosefta", "cited by tractate and chapter", C, []),
 ("rabbinic", "Aboth", "Avot", "Mishnah Avot (Pirkei Avot)", C, []),
 ("rabbinic", "Megilla, Megillah", "Megillah", "", C, []),
 ("rabbinic", "Sabb., Sabbath", "Shabbat", "", C, []),
 ("rabbinic", "Baba Kama; Bab. mez., Baba mezia; Baba bathra", "Bava Kamma; Bava Metzia; Bava Batra", "", C, []),
 ("rabbinic", "Rosch hasch., Rosch Haschana", "Rosh Hashanah", "", C, []),
 ("rabbinic", "Berachot, Berachoth", "Berakhot", "", C, []),
 ("rabbinic", "Gittin; Sota; Succa; Taanith; Erubin; Joma", "Gittin; Sotah; Sukkah; Ta'anit; Eruvin; Yoma", "", C, []),
 ("rabbinic", "Sanhedr., Sanhedrin; Menach.; Aboda sara", "Sanhedrin; Menaḥot; Avodah Zarah", "", C, []),
 ("rabbinic", "Kethub., Ketuboth; Jebamoth; Moëd-Katon; Schekalim; Maaser scheni; Edujoth; Negaim", "Ketubot; Yevamot; Mo'ed Katan; Shekalim; Ma'aser Sheni; Eduyot; Nega'im", "", C, []),
 ("rabbinic", "Tr. Soferim", "tractate Soferim", "the minor tractate Soferim", C, []),
 ("rabbinic", "Megillath Taanith", "*Megillat Ta'anit*", "the Scroll of Fasts", C, []),
 ("rabbinic", "Boraitha", "baraita", "a tannaitic teaching outside the Mishnah", C, []),
 ("rabbinic", "Mechilta", "Mekhilta", "the halakhic midrash on Exodus, cited by weekly section and leaf", C, []),
 ("rabbinic", "Sifri", "*Sifrei*", "the halakhic midrash on Numbers and Deuteronomy, cited by weekly section and column", C, []),
 ("rabbinic", "Midr. Ps.; Midr. Esther; Midr. B.", "Midrash Psalms; Midrash Esther; Midrash B.", "Midrash Tehillim; Esther Rabbah; \"B.\" is not resolved (Bereshit Rabbah or Bamidbar Rabbah)", P, []),
 ("rabbinic", "Jalkut", "*Yalkut*", "Yalkut Shimoni, cited by biblical book and leaf", C, []),
 ("rabbinic", "Pesikta", "*Pesikta*", "see Zunz's chapter 11", C, []),
 ("rabbinic", "Scheeltoth des R. Achai (Acha)", "the *She'iltot* of R. Aḥai (Aḥa)", "the She'iltot of R. Aḥa of Shabḥa (8th century)", C, []),
 ("rabbinic", "תקוני זהר", "*Tikkunei Zohar*", "", C, []),
 # ancient
 ("ancient", "Josephus gegen Apion", "Josephus, *Against Apion*", "", C, []),
 ("ancient", "Josephus vom jüdischen Kriege", "Josephus, *Jewish War*", "", C, []),
 ("ancient", "Philo de Decalogo", "Philo, *De Decalogo*", "cited by the page of an old edition of Philo", C, []),
 ("ancient", "Novella const. 146", "Novella 146", "Justinian's Novel 146 (year 553), on the reading of Scripture in the synagogues", P, []),
 # medieval and later Hebrew books
 ("hebrew", "Raschi", "Rashi", "Rashi's commentary on the Talmud, cited by tractate and leaf", C, []),
 ("hebrew", "לקוטי הפרדס", "*Likkutei ha-Pardes*", "a collection from the school of Rashi", P, []),
 ("hebrew", "Machsor Vitry", "*Maḥzor Vitry*", "", C, []),
 ("hebrew", "Maimonides H. Tefillah", "Maimonides, Hilkhot Tefillah", "Mishneh Torah, the laws of prayer", C, []),
 ("hebrew", "Alfasi; R. Nissim zu Alfasi; R. Jesaia Trani zum Alfasi", "Alfasi; R. Nissim on Alfasi; R. Isaiah di Trani on Alfasi", "the Halakhot of R. Isaac Alfasi and commentaries on them", P, []),
 ("hebrew", "Hai Gaon", "Hai Gaon", "", C, []),
 ("hebrew", "כל בו", "*Kol Bo*", "", C, []),
 ("hebrew", "ארחות חיים", "*Orḥot Ḥayyim*", "by R. Aaron ha-Kohen of Lunel", P, []),
 ("hebrew", "Abudraham; Abudraham in פירוש תפלה", "Abudarham", "R. David Abudarham's commentary on the prayers (14th century), cited by the leaf of the Venice edition", P, []),
 ("hebrew", "R. Zidkiahu in שבולי לקט", "R. Zedekiah in *Shibbolei ha-Leket*", "R. Zedekiah ben Abraham Anav, Shibbolei ha-Leket", C, []),
 ("hebrew", "R. Jacob ben Ascher in ארח חיים", "R. Jacob ben Asher in *Oraḥ Ḥayyim*", "the Tur, Oraḥ Ḥayyim", C, []),
 ("hebrew", "R. Jona in שערי תשובה", "R. Jonah in *Sha'arei Teshuvah*", "R. Jonah Gerondi, Sha'arei Teshuvah, ed. Venice 1544", P, []),
 ("hebrew", "כוזרי", "*Kuzari*", "Judah Halevi, Kuzari, cited by part and section", C, []),
 ("hebrew", "מנורת המאור", "*Menorat ha-Ma'or*", "", P, []),
 ("hebrew", "נובלות חכמה", "*Novelot Ḥokhmah*", "by Joseph Solomon Delmedigo", P, []),
 ("hebrew", "Juchasin ed. Cracau", "*Yuḥasin*, ed. Cracow", "Abraham Zacuto, Sefer Yuḥasin", C, []),
 ("hebrew", "R. Asaria de’ Rossi in Meor enajim", "R. Azariah de' Rossi in *Me'or Einayim*", "", C, []),
 ("hebrew", "R. Salomo Algasi, שמע שלמה", "R. Solomon Algazi, *Shema Shelomo*", "", P, []),
 ("hebrew", "R. Jacob Naumburg in נחלת יעקב", "R. Jacob Naumburg in *Naḥalat Ya'akov*", "a commentary on the minor tractates", P, []),
 ("hebrew", "S. Lurja’s Jam schel Schelomo", "S. Luria's *Yam shel Shelomo*", "R. Solomon Luria on Bava Kamma; the appendix has the list of the differences between the Land of Israel and Babylonia", P, []),
 ("hebrew", "יד שערים", "*Yad She'arim*", "printed Rome 1547 (so Zunz); not identified further", G, []),
 # scholars
 ("scholars", "Vitringa de Synag.", "Vitringa, *De synagoga*", "Campegius Vitringa, De synagoga vetere", P, []),
 ("scholars", "Voisin zu pugio fidei", "Voisin on the *Pugio fidei*", "Joseph de Voisin's edition, with notes, of Raymond Martini's Pugio fidei", P, []),
 ("scholars", "Buxtorf Lexic. rabb.", "Buxtorf, *Lexicon rabbinicum*", "Johannes Buxtorf, Lexicon chaldaicum, talmudicum et rabbinicum", P, []),
 ("scholars", "de Rossi, della lingua propria …", "de Rossi, *Della lingua propria* …", "Giovanni Bernardo de Rossi, Parma 1772, on the language of the Jews of Palestine in the time of Jesus", P, []),
 ("scholars", "Pfannkuche in Eichhorns Bibliothek", "Pfannkuche in Eichhorn's *Bibliothek*", "H. F. Pfannkuche, in J. G. Eichhorn's Allgemeine Bibliothek der biblischen Literatur, vol. 8", P, []),
 ("scholars", "Schnurrer in Eichhorns allg. Bibliothek", "Schnurrer in Eichhorn's *Allgemeine Bibliothek*", "C. F. Schnurrer, in the same periodical, vol. 3", P, []),
 ("scholars", "Tychsen tentamen", "Tychsen, *Tentamen*", "O. G. Tychsen, Tentamen de variis codicum Hebraicorum … generibus", P, []),
 ("scholars", "Hody de bibl. text.", "Hody, *De bibliorum textibus*", "Humphrey Hody, De bibliorum textibus originalibus", P, []),
 ("scholars", "Carpzov. Crit. sacra", "Carpzov, *Critica sacra*", "J. G. Carpzov, Critica sacra Veteris Testamenti", P, []),
 ("scholars", "Wiener Wb.", "Wiener's *Wb.*", "probably G. B. Winer, Biblisches Realwörterbuch, 2nd edition", G, []),
 ("scholars", "Wetzstein (in Orient 1842)", "Wetzstein (in *Orient* 1842)", "in the periodical Der Orient, 1842, no. 2", P, []),
 ("scholars", "Rapoport ר׳ חננאל", "Rapoport, *R. Ḥananel*", "S. J. Rapoport's biography of Rabbenu Ḥananel", C, []),
 ("scholars", "H. J. Michael", "H. J. Michael", "Heimann Joseph Michael of Hamburg, who sent Zunz notes", P, []),
]
out = [{"group": g, "zunz": z, "en": en, "full": full, "basis": b, "variants": v} for g, z, en, full, b, v in T]
(ROOT / "data" / "abbreviations.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print(len(out), "entries;", sum(1 for x in out if x["basis"] == P), "probable,", sum(1 for x in out if x["basis"] == G), "guesses")

#!/usr/bin/env python3.11
"""Vol IX ruling 26: one standard translator's note, once a sermon, at the first passage that repeats medieval teaching
against the Jewish people. Give the sites here (file, English words the marker follows); safe to run again."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOTE = ("Translator's note: This passage repeats medieval Christian teaching against the Jewish people, here translated as it stands, "
        "as part of the historical record. Such teaching is false and has done grave harm, and the churches now reject it.")
SITES = [
    ("adventus-3-s1", "third, he reproves the *negligence* of the Jewish people"),
    ("adventus-3-s2", "that is, of the Jews, who have hard and stony hearts"),
    ("adventus-3-s4", "in the people of the Jews, deserted by God on account of sin"),
    ("adventus-3-s7", "third, the *negligence of the Jews,* known to all the world"),
    ("circumcisio-s1", "The Jews had a hard heart"),
    ("coena-domini-s1", "The Jew gathers these words, understanding them to the letter"),
    ("coena-domini-s2", "there meets us the Jewish synagogue"),
    ("coena-domini-s5", "moved by envy, is the Jewish people"),
    ("dominica-de-passione-s3", "Because the Jews were men unbending for the understanding of the divine mysteries"),
    ("dominica-in-palmis-s1", "secondly, by *his mother, the synagogue,* with the diadem of thorns"),
    ("dominica-in-palmis-s2", "by his stepmother the synagogue"),
    ("epiphania-s1", "O you Jews, see, you, carnal and presumptuous, have lost kingdom and priesthood through your pride"),
    ("epiphania-s4", "as the infatuated Jews understand it"),
    ("infra-octavam-epiphaniae-s1", "thirdly, in *compassion* for the blinding of the Jews"),
    ("infra-octavam-nativitatis-s1", "But the wicked Jews"),
    ("parasceve-s1", "on the part of the Jews most impious"),
    ("parasceve-s2", "signifies the Jewish people, who at first were acceptable to the Lord"),
    ("quadragesima-2-feria-2", "the due *punishing* of the *Jews* who crucified him"),
    ("quinquagesima", "by the *malignity* of the Jewish people"),
    ("pascha-feria-2", "violent persecution of the Jews"),
    ("resurrectio-s1", "blinder than the blindness of the Jews"),
    ("resurrectio-s3", "namely the Jews"),
    ("sexagesima", "*forgetting* her *people,* the Jewish"),
]
bad = 0
for name, words in SITES:
    p = f"{ROOT}/vol9/bon-stemp-{name}.md"
    t = open(p, encoding="utf-8").read()
    if "[^tr-jews]" in t:
        continue
    a, b, n = t.index("\n## English"), t.index("\n## Apparatus"), t.index("\n## Notes")
    en = t[a:b]
    # let markers and line breaks stand between the words
    rx = re.compile(r"(?:\s|\[\^[^\]]+\])+".join(re.escape(w) for w in words.split()))
    m = rx.search(en)
    if not m:
        print("NOT FOUND", name, "|", words); bad += 1; continue
    e = m.end()
    while e < len(en) and en[e] in ",;*":        # the marker follows closing punctuation
        e += 1
    en = en[:e] + "[^tr-jews]" + en[e:]
    app = t[b:n].rstrip()
    tail = "\n\n---" if app.endswith("---") else ""
    app = app[:-3].rstrip() if tail else app
    open(p, "w", encoding="utf-8").write(t[:a] + en + app + f"\n\n[^tr-jews]: **En.** {NOTE}" + tail + "\n" + t[n:])
    print("ok", name, "...", en[max(0, e - 60):e + 14].replace("\n", " "))
sys.exit(bad > 0)

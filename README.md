
# Verb Conjugator.py



While I am learning Python and French, I wanted to practise my knowledge and improve my learning and help others as well. 📚🇫🇷🐍

For online Verb Conjugators, you can find some lovely sites like [Lingolia's French Verb Conjugator](https://francais.lingolia.com/en/grammar/conjugator) 🌐, but to practise Python, and my French, both at Beginner levels BTW, I created this Python project. 🐍🇫🇷


I will prepare and add more verbs and useful features in the future as my knowledge expands in Python and French. 💡

![Most Common French Verbs Mindmap by Eylul](https://github.com/eylulucar/French/assets/47148095/72d97a90-5ddf-4979-be50-9c79ad893dd3)


## Version 2.0 — conjugueur de l’indicatif

Avec Python 3.8 ou ultérieur, sans installation de bibliothèque :

```sh
python3 Verb_Conjugator_for_French.py --list
python3 Verb_Conjugator_for_French.py aller finir
python3 Verb_Conjugator_for_French.py manger --temps imparfait
python3 Verb_Conjugator_for_French.py --all --temps futur --output futur.txt
python3 -m unittest -v
```

Sans argument, le programme demande un infinitif. Le répertoire est volontairement limité aux verbes étudiés. Un verbe inconnu produit un message explicite. L’export crée un nouveau fichier et protège les fichiers existants.

**Une idée pour réviser.** Pour le présent, compare *je finis* et *nous finissons* ; pour l’imparfait, observe *je mangeais* et *nous mangions*. Au futur simple, mémorise le radical irrégulier avec le verbe : *aller → ir- → tu iras*. Le verbe impersonnel *falloir* s’emploie ici uniquement avec *il*.

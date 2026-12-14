# L’Ombre autonome · Shade That Yields
[Read in English](README.md)

**Et si un pare-soleil s’ouvrait avec la chaleur, mais cédait à une rafale sans moteur ?** Un projet du TRM Open Hardware Studio, par [The Rebel Marketer](https://therebelmarketer.jlkreiss.com).

Un vérin à cire pousse le pare-soleil par une liaison débrayable. Un loquet distinct est censé libérer cette liaison sous un effort excessif ; un ressort de rappel peut alors fermer le pare-soleil sans repousser le vérin chaud. Une fois libérée, la liaison reste ouverte jusqu’à un réarmement manuel, vérin froid. Aucun composant électrique n’est proposé.

**v0.1 : concept de mécanisme sur table seulement.** Aucun prototype, effort de déclenchement étalonné, essai au vent, ancrage, résultat thermique ou montage extérieur n’est vérifié. Ce n’est ni un produit de façade ni un dispositif de sécurité. Le modèle simulé vérifie la logique, pas les efforts ni la fiabilité des pièces.

- [Dessin de principe modifiable](mechanism.svg)
- [Protocole sur table et cas de panne](BENCH.fr.md) · [Version anglaise](BENCH.md)
- [Modèle logique](shade_model.py) et [tests](test_shade_model.py) : lancer `python3 -m unittest -v`.
- [Principe du vérin à cire](https://www.baylissautovents.co.uk/technical-information/) et [antécédent motorisé de repli au vent](https://www.somfy.co.uk/products/9154224/eolis-rts). Ces sources ne valident pas notre conception et nous ne revendiquons pas une nouveauté absolue.

Premier retour utile d’un atelier : maintenir le vérin sorti, déclencher le débrayage, enlever l’effort appliqué et dire si le bras se ferme et reste fermé. Un blocage, un rebond ou une fermeture incomplète compte comme un échec.

**Licences :** [CERN-OHL-S-2.0](LICENSE-CERN-OHL-S-2.0.txt) pour le dessin modifiable ; [CC BY-SA 4.0](LICENSE-CC-BY-SA-4.0.txt) pour la documentation ; [MIT](LICENSE-MIT.txt) pour le logiciel et les tests.

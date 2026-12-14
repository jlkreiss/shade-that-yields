# Shade That Yields · L’Ombre autonome
[Lire en français](README.fr.md)

**What if a shade could open in the heat, yet yield to a gust without a motor?** A [The Rebel Marketer](https://therebelmarketer.jlkreiss.com) project from TRM Open Hardware Studio.

A wax actuator pushes the shade open through a releasable link. A separate latch is meant to drop that link under excess load; a return spring can then close the shade without forcing the hot actuator backward. An open link stays disengaged until a person resets it with the actuator cold. No electrical components are proposed.

**v0.1: tabletop mechanism concept only.** No physical prototype, calibrated release load, wind test, mounting design, thermal performance or exterior installation is verified. This is not a building or safety product. The simulated model checks the logic, not the force or reliability of the linkage.

- [Editable principle drawing](mechanism.svg)
- [Tabletop protocol and failure cases](BENCH.md) · [French version](BENCH.fr.md)
- [Logic model](shade_model.py) and [tests](test_shade_model.py): run `python3 -m unittest -v`.
- [Wax actuator principle](https://www.baylissautovents.co.uk/technical-information/) and [motorized wind retraction precedent](https://www.somfy.co.uk/products/9154224/eolis-rts). Neither source validates this design; no claim of novelty across existing products is made.

The first useful workshop result is simple: hold the actuator in its extended position, trigger release, remove the external load, and report whether the arm closes and stays closed. Report sticking, bouncing or incomplete closure as failures.

**Licences:** [CERN-OHL-S-2.0](LICENSE-CERN-OHL-S-2.0.txt) for the editable mechanism drawing; [CC BY-SA 4.0](LICENSE-CC-BY-SA-4.0.txt) for documentation; [MIT](LICENSE-MIT.txt) for the software and tests.

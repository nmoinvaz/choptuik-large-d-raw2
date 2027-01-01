TRUE = "G025 G026 G027 G030 G031 G032 G035 G036 G037 G040 G041 N001 N002 N003 N004 N006 N007 N008 N009 N010 L001 L002"
BAD = [
 ("G024", "cannot tell", "No finding or note states the center-size rule or its 75 to 90 % cut of the miss; only the graph's own data carry it.",
  "solver/inner_conv/data/mode_field.csv, solver/newmath/chain_high.csv", "", "", "current"),
 ("G028", "cannot tell", "Solved values of 10 of the 19 dots are in no tracked file and no finding records the run, and notes/MODE_FIELD_DD.md still says solution 20 was not run; the 9 tracked solves agree within 0.027.",
  "solver/newmath/mode_tones_solved_20.csv, solver/newmath/chain_forecast_20.csv, notes/MODE_FIELD_DD.md", "", "", "current"),
 ("G029", "overclaims", "It says the dots of every solution meet, but the meetings are read for solutions 2 to 7, 9 and 10 only; the white ring for solution 10 is also no longer a forecast.",
  "F1283, notes/DOTS_MOVE.md", "", "The two lowest growth dots of solutions 2 to 7, 9 and 10 meet, each a step of 6.5 to 7.2 dimensions higher than the one before, and the step seems to settle near 7.2.", "current"),
 ("G033", "overclaims", "It gives the wrong moment as the whole cause of the miss, but the graph's own middle bars show that rough reading between solved points is part of it; no finding states this test.",
  "F1293, notes/PULL_STRENGTH.md", "", "The pull rule missed because it read roughly between solved points and compared solutions at the wrong moment; with both mended it brings solution 10 under the pass mark.", "current"),
 ("G034", "overclaims", "It says every solution, but the meeting is read for solutions 2 to 6 and the curve is made from solutions 5 to 9.",
  "F1293, R047", "", "The two lowest dots of solutions 2 to 9 meet when the echo is 1.57 to 1.65 times as long as at infinite D.", "current"),
 ("G038", "cannot tell", "No finding, note or data file records the forecast for solution 11 at D 100, 96.5 and 85 or its solves, so the 'before it was solved' cannot be checked.",
  "F1293 (the line for solutions 5 to 9 only)", "", "", "current"),
 ("G039", "overclaims", "It includes solution 7 at D 53.1, but the finding gives solutions 2 to 6; the derived value for 7 is 0.2 above the curve through solves.",
  "F1325, solver/inner_conv/data/large_d_rates_meet.csv", "", "The D at which the two lowest rates of solutions 2 to 6 meet follow from the equations at infinite D, 19.23 to 45.9; solution 7 comes out 0.2 above its solved curve.", "current"),
 ("G042", "outdated", "The hollow rings and the warning say modes of the solutions without an echo are not counted from 9 up, but 10 and 11 to 20 are now counted; the row also cites the superseded F1140.",
  "F1354, F1347, F1167", "", "", "current"),
]

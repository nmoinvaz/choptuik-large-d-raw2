TRUE = "F007 F008 F009 F010 F011 C001 C002 C003 G002 G003 G005 G006 G007 G008 G009 G010 G011 G013 G016 G018 G019 G020 G021"
BAD = [
 ("G001", "overclaims", "It states 2n - 1 growing disturbances for every solution n, but that is solved for n = 1 to 11 only and is a conjecture beyond; the row also cites the superseded F1096.",
  "F1167, F1244, F1108, R033", "", "At infinite D every growth rate of a solution is the rate of a weak field on it plus 2, and solutions 1 to 11 have 1, 3, 5 and so on to 21 growing disturbances.", "current"),
 ("G004", "overclaims", "The 0.1 % at solution 11 comes from a bend recipe added after solution 11 was solved, so it is not a forecast; 'every solution' is shown for 8 to 11 only.",
  "F1245, F1244, solver/newmath/plot_chain_forecast.py", "", "The growth dots of solutions 8 to 11 bend the same way, a little more each time, and the bend of solutions 8 to 10 carried on gives solution 11 to 0.1 % of a step, checked after it was solved.", "current"),
 ("G012", "overclaims", "It says the lowest dots of every solution from 2 to 10 meet at 0.116 to 0.138, but solution 8 is followed only to D 60.7, before its meeting.",
  "F1283", "", "On the scale solution number over D - 2 the two lowest growth dots of solutions 2 to 7, 9 and 10 meet at nearly the same place, 0.116 to 0.138.", "current"),
 ("G014", "overclaims", "'Within 0.025' holds for solutions 2 to 6 as drawn; over solutions 2 to 12 and 15 the miss is up to 0.064.",
  "F1265, R038", "", "All growth dots of solutions 2 to 6 but the front one are the tones of the solution with its echo averaged out, and adding the echo back as a small correction brings them within 0.025.", "current"),
 ("G015", "overclaims", "It says the dots lie on a straight line at their real frequencies, but the chain is bent by a few percent of a step.",
  "F1245, G004", "At their real frequencies the growth dots climb one gently bent line", "At their real frequencies the growth dots lie close to a straight line, bent by a few percent of a step; the closed curve comes only from folding.", "current"),
 ("G017", "overclaims", "It says the forecast was made before the solve; the finding and the note say only that it was stored before it was scored.",
  "F1265, notes/MODE_TONES.md", "", "A forecast from the averaged echo alone, stored before it was scored, hits the nine well solved dots of solution 20 within 1.3 % of a step.", "current"),
 ("G023", "cannot tell", "No finding or note states that the gaps in average growth shrink as 1/number, and none carries the one-curve reading of rows 1 and 2.",
  "notes/CHAIN_FINITE_D.md, solver/newmath/chain_finite_rates.csv", "", "", "current"),
]

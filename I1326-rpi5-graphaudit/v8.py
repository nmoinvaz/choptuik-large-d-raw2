# true rows whose data file holds solution 5 below D 6.25 from the old solver (old_s5.py)
_OLD = 'Still true; its data file holds solution 5 at D 6 from the old solver (about 1e-5 off), so redraw when the data is remade.'
NOTE = {i: (_OLD, 'F1395, F1404, ' + f) for i, f in {
    'C003': 'solver/newmath/reversal_core.csv', 'C010': 'solver/newmath/center_pole.csv',
    'L028': 'solver/newmath/hidden_horizon_omega.csv', 'P015': 'solver/newmath/period_closure.csv'}.items()}
NOTE['F012'] = ('Still true; its data file holds solution 5 at D 5.875 to 6.125 from the old solver (up to 5.5e-5 off), so redraw when the data is remade.',
                'F1395, F1404, solver/newmath/reversal_switch_swing.csv')

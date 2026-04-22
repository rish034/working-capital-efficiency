def simulate_ccc(model, sample, ar=1.0, inv=1.0, ap=1.0):
    scenario = sample.copy()
    scenario['Accounts_Receivable'] *= ar
    scenario['Inventory'] *= inv
    scenario['Accounts_Payable'] *= ap
    
    return model.predict(scenario)[0]
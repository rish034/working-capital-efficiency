def calculate_ccc(df):
    df['DSO'] = (df['Accounts_Receivable'] / df['Revenue']) * 365
    df['DIO'] = (df['Inventory'] / df['COGS']) * 365
    df['DPO'] = (df['Accounts_Payable'] / df['COGS']) * 365
    df['CCC'] = df['DSO'] + df['DIO'] - df['DPO']
    return df
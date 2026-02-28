def ip():
    stk_lvls = int(input('enter:'))
    orders = int(input('enter:'))
    returns = int(input('enter:'))
    return [stk_lvls, orders, returns]
def gen_report():
    foo = ip()
    print('stock levels:' ,foo[0])
    print('orders:', foo[1])    
    print('returns:' ,foo[2])
gen_report()
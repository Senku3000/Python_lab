from collections import defaultdict
pdts = defaultdict(int)
def add_itm(item):
    pdts[item] += 1
def delete_itm(item):
    if pdts[item] > 0:
        pdts[item] -= 1
def browser_item(item):
    return pdts[item] >= 1
def update_item(item, new_qty):
    pdts[item] = new_qty

ext = 'y'
while ext == 'y':
    foo = input('enter choice (create, read, update, delete):')
    if foo == 'create':
        item = input('enter:')
        add_itm(item)
    elif foo =='read':
        item = input('enter:')
        print(browser_item(item))
    elif foo == 'update':
        item = input('enter:')
        qty = int(input('enter qty:'))
        update_item(item, qty)
    elif foo == 'delete':
        item = input('enter:')
        delete_itm(item)
    ext = input('would you like to continue (y/ n):')



def calistir(girdi='test'):
    onceki = 'plugins/eklenti_15.py'
    print('Onceki eklenti kontrolu:', onceki)
    return f'Eklenti #16 calisti | girdi={girdi}'

if __name__ == '__main__':
    print(calistir('otomatik-test'))

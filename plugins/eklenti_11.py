def calistir(girdi='test'):
    onceki = 'plugins/eklenti_10.py'
    print('Onceki eklenti kontrolu:', onceki)
    return f'Eklenti #11 calisti | girdi={girdi}'

if __name__ == '__main__':
    print(calistir('otomatik-test'))

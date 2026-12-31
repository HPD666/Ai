def calistir(girdi='test'):
    onceki = 'plugins/eklenti_20.py'
    print('Onceki eklenti kontrolu:', onceki)
    return f'Eklenti #21 calisti | girdi={girdi}'

if __name__ == '__main__':
    print(calistir('otomatik-test'))

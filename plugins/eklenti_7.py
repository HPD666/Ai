def calistir(girdi='test'):
    onceki = 'plugins/eklenti_6.py'
    print('Onceki eklenti kontrolu:', onceki)
    return f'Eklenti #7 calisti | girdi={girdi}'

if __name__ == '__main__':
    print(calistir('otomatik-test'))

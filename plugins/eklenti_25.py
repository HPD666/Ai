def calistir(girdi='test'):
    onceki = 'plugins/eklenti_24.py'
    print('Onceki eklenti kontrolu:', onceki)
    return f'Eklenti #25 calisti | girdi={girdi}'

if __name__ == '__main__':
    print(calistir('otomatik-test'))

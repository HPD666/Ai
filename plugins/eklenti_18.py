def calistir(girdi='test'):
    onceki = 'plugins/eklenti_17.py'
    print('Onceki eklenti kontrolu:', onceki)
    return f'Eklenti #18 calisti | girdi={girdi}'

if __name__ == '__main__':
    print(calistir('otomatik-test'))

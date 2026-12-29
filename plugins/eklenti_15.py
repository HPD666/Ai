def calistir(girdi='test'):
    onceki = 'plugins/eklenti_14.py'
    print('Onceki eklenti kontrolu:', onceki)
    return f'Eklenti #15 calisti | girdi={girdi}'

if __name__ == '__main__':
    print(calistir('otomatik-test'))

def calistir(girdi='test'):
    onceki = 'plugins/eklenti_4.py'
    print('Onceki eklenti kontrolu:', onceki)
    return f'Eklenti #5 calisti | girdi={girdi}'

if __name__ == '__main__':
    print(calistir('otomatik-test'))

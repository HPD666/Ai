def calistir(girdi='test'):
    onceki = 'plugins/eklenti_19.py'
    print('Onceki eklenti kontrolu:', onceki)
    return f'Eklenti #20 calisti | girdi={girdi}'

if __name__ == '__main__':
    print(calistir('otomatik-test'))

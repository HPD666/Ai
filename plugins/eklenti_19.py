def calistir(girdi='test'):
    onceki = 'plugins/eklenti_18.py'
    print('Onceki eklenti kontrolu:', onceki)
    return f'Eklenti #19 calisti | girdi={girdi}'

if __name__ == '__main__':
    print(calistir('otomatik-test'))

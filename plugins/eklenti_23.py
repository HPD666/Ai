def calistir(girdi='test'):
    onceki = 'plugins/eklenti_22.py'
    print('Onceki eklenti kontrolu:', onceki)
    return f'Eklenti #23 calisti | girdi={girdi}'

if __name__ == '__main__':
    print(calistir('otomatik-test'))

#!/usr/bin/python3
if __name__ == "__main__":
    import sys
    if len(sys.argv)-1 == 0:
        print(len(sys.argv)-1, 'arguments.')
    elif len(sys.argv)-1 == 1:
        print(len(sys.argv)-1, 'argument:')
    else:
        print(len(sys.argv)-1, 'arguments:')
    for i in range(len(sys.argv)):
        if i > 0:
            print('{}: {}'.format(i,sys.argv[i]))
    
#!/usr/bin/python3
if __name__ == "__main__":
    import sys
    for i in range(len(sys.argv)):
        if i > 0:
            print(i, ':', sys.argv[i])

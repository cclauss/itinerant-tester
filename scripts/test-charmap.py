import locale


def main():
    encoding = locale.getdefaultlocale()[1]
    if not encoding:
        return False

    textmap = {
        "cp936": "\u4e2d\u6587",
        "cp1252": "Lat\u012bna",
        "cp932": "\u306b\u307b\u3093\u3054",
    }
    if encoding in textmap:
        print(textmap[encoding])
    return True


if __name__ == "__main__":
    print(main())

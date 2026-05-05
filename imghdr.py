import filetype

def what(file, h=None):
    kind = filetype.guess(h if h else file)
    if kind is None:
        return None
    # match imghdr's return value style
    ext = kind.extension
    return 'jpeg' if ext == 'jpg' else ext

"""
Note - I added this file as imghdr was removed from the Python 3.13 package. So had to get a workaround
"""
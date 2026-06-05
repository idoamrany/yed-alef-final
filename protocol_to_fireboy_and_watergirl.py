


def send_protocol (msg,socket):
    msg_len = str(len(msg))
    msg_len += '#'
    socket.sendall((msg_len +msg).encode())

def receive_protocol (socket):
    msg_len = ""
    rec = True
    while rec:
        char = socket.recv(1).decode()
        if char == '#':
            rec = False
        else:
            msg_len += char

    msg_len = int(msg_len)
    msg = ""
    while len(msg) < msg_len:
        part = socket.recv(msg_len - len(msg)).decode()
        msg += part

    return msg


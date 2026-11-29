class Node:
    def __init__(self, sid, name, artist, duration):
        self.sid = sid
        self.name = name
        self.artist = artist
        self.duration = duration
        self.next = None
class SCLL:
    def __init__(self):
        self.head = None
    # 1. Add song at end
    def add_end(self, sid, name, artist, duration):
        new = Node(sid, name, artist, duration)
        if self.head is None:
            self.head = new
            new.next = self.head
        else:
            temp = self.head
            while temp.next != self.head:
                temp = temp.next
            temp.next = new
            new.next = self.head
    # 2. Add song at beginning
    def add_begin(self, sid, name, artist, duration):
        new = Node(sid, name, artist, duration)
        if self.head is None:
            self.head = new
            new.next = self.head
        else:
            temp = self.head
            while temp.next != self.head:
                temp = temp.next
            new.next = self.head
            temp.next = new
            self.head = new
    # 3. Delete song using ID
    def delete(self, sid):
        if self.head is None:
            print("Playlist is empty")
            return
        temp = self.head
        prev = None
        # Search for the song
        while True:
            if temp.sid == sid:
                break
            prev = temp
            temp = temp.next
            if temp == self.head:
                print("Song not found")
                return
        # Only one node
        if temp.next == self.head and temp == self.head:
            self.head = None
        # Delete first node
        elif temp == self.head:
            last = self.head
            while last.next != self.head:
                last = last.next
            self.head = self.head.next
            last.next = self.head
        # Delete other node
        else:
            prev.next = temp.next
        print("Song deleted")
    # 4. Display songs
    def display(self):
        if self.head is None:
            print("Playlist is empty")
            return
        temp = self.head
        while True:
            print(temp.sid, temp.name, temp.artist, temp.duration)
            temp = temp.next
            if temp == self.head:
                break
    # 5. Search song
    def search(self, sid):
        if self.head is None:
            print("Playlist is empty")
            return
        temp = self.head
        while True:
            if temp.sid == sid:
                print("Song found:", temp.name)
                return
            temp = temp.next
            if temp == self.head:
                break
        print("Song not found")
# Main program
playlist = SCLL()
while True:
    print("\n--- MUSIC PLAYLIST ---")
    print("1. Add at end")
    print("2. Add at beginning")
    print("3. Delete song")
    print("4. Display")
    print("5. Search")
    print("6. Exit")
    ch = int(input("Enter choice: "))
    if ch == 1:
        sid = int(input("Song ID: "))
        name = input("Song Name: ")
        artist = input("Artist: ")
        duration = float(input("Duration: "))
        playlist.add_end(sid, name, artist, duration)
    elif ch == 2:
        sid = int(input("Song ID: "))
        name = input("Song Name: ")
        artist = input("Artist: ")
        duration = float(input("Duration: "))
        playlist.add_begin(sid, name, artist, duration)
    elif ch == 3:
        sid = int(input("Enter ID to delete: "))
        playlist.delete(sid)
    elif ch == 4:
        playlist.display()
    elif ch == 5:
        sid = int(input("Enter ID to search: "))
        playlist.search(sid)
    elif ch == 6:
        break
    else:
        print("Invalid choice")
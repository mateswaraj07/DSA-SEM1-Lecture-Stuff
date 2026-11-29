"""
Music Playlist Management System. (Doubly Linked List)
Try writing:
- Node class
- DLL class
- Insert at beginning
- Insert at end
- Delete by Song ID
- Forward display
- Backward display
"""
class Node:
    def __init__(self, sid, name, artist, duration):
        self.sid = sid
        self.name = name
        self.artist = artist
        self.duration = duration
        self.prev = None
        self.next = None
class DLL:
    def __init__(self):
        self.head = None
    # 1. Add song at the end
    def add_end(self, sid, name, artist, duration):
        new = Node(sid, name, artist, duration)
        if self.head is None:
            self.head = new
        else:
            temp = self.head
            while temp.next is not None:
                temp = temp.next
            temp.next = new
            new.prev = temp
        print("Song added successfully")
    # 2. Add song at the beginning
    def add_begin(self, sid, name, artist, duration):
        new = Node(sid, name, artist, duration)
        new.next = self.head
        if self.head is not None:
            self.head.prev = new
        self.head = new
        print("Song added successfully")
    # 3. Delete song using Song ID
    def delete(self, sid):
        temp = self.head
        while temp is not None:
            if temp.sid == sid:
                # If deleting first node
                if temp.prev is None:
                    self.head = temp.next
                    if self.head is not None:
                        self.head.prev = None
                else:
                    temp.prev.next = temp.next
                    if temp.next is not None:
                        temp.next.prev = temp.prev
                print("Song deleted successfully")
                return
            temp = temp.next
        print("Song not found")
    # 4. Display forward
    def display_forward(self):
        if self.head is None:
            print("Playlist is empty")
            return
        temp = self.head
        while temp is not None:
            print(temp.sid, temp.name, temp.artist, temp.duration)
            temp = temp.next
    # 5. Display backward
    def display_backward(self):
        if self.head is None:
            print("Playlist is empty")
            return
        temp = self.head
        # Go to last node
        while temp.next is not None:
            temp = temp.next
        # Display from last to first
        while temp is not None:
            print(temp.sid, temp.name, temp.artist, temp.duration)
            temp = temp.prev
    # 6. Search song using Song ID
    def search(self, sid):
        temp = self.head
        while temp is not None:
            if temp.sid == sid:
                print("Song found")
                print("ID:", temp.sid)
                print("Name:", temp.name)
                print("Artist:", temp.artist)
                print("Duration:", temp.duration)
                return
            temp = temp.next
        print("Song not found")
# Main program
playlist = DLL()
while True:
    print("\n--- MUSIC PLAYLIST ---")
    print("1. Add song at end")
    print("2. Add song at beginning")
    print("3. Delete song")
    print("4. Display forward")
    print("5. Display backward")
    print("6. Search song")
    print("7. Exit")
    ch = int(input("Enter your choice: "))
    if ch == 1:
        sid = int(input("Enter Song ID: "))
        name = input("Enter Song Name: ")
        artist = input("Enter Artist: ")
        duration = float(input("Enter Duration: "))
        playlist.add_end(sid, name, artist, duration)
    elif ch == 2:
        sid = int(input("Enter Song ID: "))
        name = input("Enter Song Name: ")
        artist = input("Enter Artist: ")
        duration = float(input("Enter Duration: "))
        playlist.add_begin(sid, name, artist, duration)
    elif ch == 3:
        sid = int(input("Enter Song ID to delete: "))
        playlist.delete(sid)
    elif ch == 4:
        playlist.display_forward()
    elif ch == 5:
        playlist.display_backward()
    elif ch == 6:
        sid = int(input("Enter Song ID to search: "))
        playlist.search(sid)
    elif ch == 7:
        print("Exiting playlist")
        break
    else:
        print("Invalid choice")
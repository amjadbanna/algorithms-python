# Amjad Albanna || Student ID: 9007200

class SongNode:
    def __init__(self,title):
        self.title = title
        self.next = None 


class MusicPlaylist:
    def __init__(self):
        self.head= None
        self.tail= None
        self.size = 0



    # function to add songs into the playlist
    # Time : O(1)
    # Space : O(1)
    def add_song(self, title):
        new_song = SongNode(title)
        if self.size == 0: # Special case if playlist is empty
            self.tail= self.head = new_song # we assign head and tail to the new song
        else:
            self.tail.next = new_song # add the new song into the end of the list
            self.tail = new_song # assing the new song to be the new tail
        self.size += 1


    # function to update a song in a certain index 
    # Time = O(n) we used a loop and loops count as O(N)
    # Space = O(1) one pointer is used which is current

    def update_song(self,index, new_title):
        if index < 0 or index >= self.size: # Special case to check if the index is valid
            print(f"No Songs found at index {index}")
            return False
            
        current = self.head # start from the head of the playlist
        for _ in range(index): # looping until we reach the index times
            current = current.next
        current.title = new_title # set the selected index to be the new title
        return True
        

    # function to remove a song in a certain index
    # Time = O(n) 
    # Space = O(1) only 2 pointers are used and they count as part of the list
    def remove_song(self,index):
        # handling special case
        if index < 0 or index >= self.size:
            print(f"Nothing found at index {index}")
            return False
            
        #removing head 
        if index == 0:
            self.head = self.head.next # assign the head into the next node or song
            if self.size == 1: # if theres only one song
                self.head = self.tail = None
            self.size -=1 # decrease the size of the list by one because of the removal
            return True
            
        # traverse to node before the one to remove 
        current = self.head
        for _ in range(index-1): # loop through the list until it reaches the song before the selected one.
            current = current.next # move current to the next song each time
        to_delete = current.next # current.next is the song we want to remove
        current.next = to_delete.next # this skips over the node we want to delete and removes it from the playlist

        if to_delete == self.tail:
            self.tail = current # update the tail to be the song previous to the one we deleted

        self.size -= 1
        return True
            

    # function to play all the songs in the music playlist
    # time = O(n) because of the while loop
    # Space = O(1)
    def play_songs(self):
        # special case if playlist is empty
        if self.size == 0:
            print(f"no songs found")

        current = self.head # set the current song to the first one so we can play the songs by order 
        while current: # Loop through the entire playlist starting from the head 
            print(f"Now Playing: {current.title}")
            current = current.next # after printing it goes to the next song until there are no songs available





playlist = MusicPlaylist()
playlist.add_song("Imagine")
playlist.add_song("Bohemian Rhapsody")
playlist.add_song("Hotel California")
playlist.play_songs()
print("\nUpdating song at position 1 to 'Let It Be'")
playlist.update_song(1, "Let It Be")
print("\nRemoving song at position 0")
playlist.remove_song(0)
print("\nCurrent Playlist:")
playlist.play_songs()







                
            



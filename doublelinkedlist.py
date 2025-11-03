# week 7
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None

class DoubledLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def add_front(self, new):
        if self.head == None:
            self.head = new
            self.tail = new
            # eğer baş yoksa hiçbir şey yoktur. o zaman yeni bir şey ekleyince baş da son da o yeni eklediğimizdir
        else:
            new.next = self.head #normalde head'in next'i kendinden sonra gelen ikinciyi gösteriyor. o yüzden new'in next'i eski head'i göstermeli
            self.head.prev = new # eski head'in prev'i de yeni head yani new'i göstermeli
            self.head = new #yeni head de new oluyor artık

    def add_back(self, new):
        if self.tail == None:
            self.tail = new
            self.head = new
            #aynı mantık son boşsa hiçbir şey yoktur. yeni bir şey ekleyince o hem baş olur hem de son
        else:
            self.tail.next = new # tail'in next'i yeni eklediğimizi gösteriyor
            new.prev = self.tail # yeni eklediğimizin prev'i eski tail
            self.tail = new # yeni tail new oluyor

    def add_after_to_(self, new, search):
        temp = self.head
        if search != None:
            while temp != search:
                temp = temp.next
        # temp şu an eklemek istediğimiz şeyin başını tutuyor. temp'in next'ine new ekliycez
        new.next = temp.next
        new.prev = temp
        temp.next = new
        temp.next.next.prev = new

    def traverse_from_head(self):
        temp = self.head
        while temp != None:
            print(temp.data, end=" ")
            temp = temp.next

    def traverse_from_tail(self):
        temp = self.tail
        while temp != None:
            print(temp.data, end=" ")
            temp = temp.prev


deneme1 = Node("bu")
deneme2 = Node("bir")
deneme3 = Node("deneme")
deneme4 = Node("cümlesidir")
deneme5 = Node("arayagiren")
deneme6 = Node("hehhe")
deneme7 = Node("bişeygeldiaklıma")

deneme = DoubledLinkedList()
deneme.add_back(deneme1) #bu
deneme.add_back(deneme2) #bir
deneme.add_back(deneme3) #deneme
deneme.add_back(deneme4) #cümlesidir
deneme.add_after_to_(deneme5, deneme2)
deneme.add_after_to_(deneme6, deneme1)
deneme.add_after_to_(deneme7, deneme6)

print("düzden:")
deneme.traverse_from_head()
print("\n\ntersten:  ")
deneme.traverse_from_tail()
deneme.find("hehhe")
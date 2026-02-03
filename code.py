# Class and Object Example – Instagram Reel


class Instagram:
    # Constructor method to initialize object attributes
    def __init__(self, title, description, creator_name, location):
        self.title = title                  # Instance variable for reel title
        self.description = description      # Instance variable for reel description
        self.creator_name = creator_name    # Instance variable for creator name
        self.location = location            # Instance variable for reel location
        self.likes = 0                      # Instance variable to store likes count
        self.comments = []                  # List to store comments (list of strings)

    # Method to display reel title
    def display_title(self):
        print("The title of the reel is:", self.title)

    # Method to display reel description
    def display_description(self):
        print("The description of the reel is:", self.description)

    # Method to display creator name
    def display_creator(self):
        print("Creator Name:", self.creator_name)

    # Method to display location
    def display_location(self):
        print("Location:", self.location)

    # Method to display likes count
    def display_likes(self):
        print("The likes of the reel is:", self.likes)

    # Method to display all comments
    def display_comments(self):
        print("Comments on the reel:")
        for comment in self.comments:
            print("-", comment)

    # Method to like the reel
    def liked(self):
        self.likes += 1

    # Method to dislike the reel
    def disliked(self):
        if self.likes > 0:
            self.likes -= 1

    # Method to add a comment
    def add_comment(self, comment):
        self.comments.append(comment)


# Object Instantiation
reel1 = Instagram(
    "Dancing",
    "Dancing with friends",
    "Varsha",
    "Bengaluru"
)

reel2 = Instagram(
    "Finance Minister Conference",
    "Conference with friends",
    "Storm",
    "Delhi"
)

# Operations on reel1
reel1.liked()
reel1.liked()
reel1.add_comment("Nice dance!")
reel1.add_comment("Amazing energy!")

# Operations on reel2
reel2.liked()
reel2.add_comment("Very informative session")

# Display details
reel1.display_likes()
reel1.display_comments()

reel2.display_likes()
reel2.display_comments()

# Display memory allocation (object address)
print(id(reel1))
print(id(reel2))

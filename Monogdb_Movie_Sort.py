from pymongo import MongoClient

# Replace <db_password> with your actual password
connection_string = "mongodb+srv://aliahmed_db_user:<aliahmed_db_user>@cluster0.tiyfq6k.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0"
client = MongoClient(connection_string)

# Access the sample_mflix database and movies collection
db = client["sample_mflix"]
movies_collection = db["movies"]

# Sort movies by title (ascending)
sorted_movies = movies_collection.find().sort("title", 1)

# Print the first 10 sorted movie titles
for movie in sorted_movies.limit(10):
    print(movie.get("title"))

    
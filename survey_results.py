'''
IS 303-A03, Survey Results
Sierra Andreason
Overview: Processes survey responses (of movies??) and produces a summary report

Inputs: 
-user's ratings (float)
-pre-made dictionary's ratings (float)

Processes: 
-Filter responses by score range (Filter)
-Find Max/min ratings (Min/Max)
-Count categories (Accumulator)
-Find the average rating (Just sum of each item / total len(items))
-for loop, each loop

Outputs: 
-f-string summary of at least two of the loop patterns
-Summary of movies

'''

movies = [
{"Name":"Alice in Wonderland", "Genre": "Family", "Rating": 6.4},
{"Name": "Man of Steel", "Genre": "Action", "Rating": 7.1},
{"Name": "Inkheart", "Genre":"Fantasy", "Rating": 7.9}
]

choice = " "
category_count = 0


while choice != "5":
 print(f"\n-----Hello! Welcome to the Data Survey Response Center!-----")
 print(f"\nWhat would you like to do? ")
 print(f"1. Add a Survey Reponse ")
 print(f"2. Filter by Ratings ")
 print(f"3. Count Number of Categories ")
 print(f"4. Calculate: Best/Worst Ratings, Avg Ratings ")
 print(f"5. Summary Report and Exit. ")

 choice = input("Choose an option above! ")
 if choice == "1":
  add_more = "yes"

 #Collect the inputs
  while add_more.lower() == "yes":
   name = input("What's the movie's name? ").strip().title()
   genre = input("What's the movie's genre? ").strip().capitalize()
   rating = float(input("What's the movie's rating? "))

   movies.append({"Name": name, "Genre": genre, "Rating": rating})
   print(f"Congrats! You've added a new Survey result! ")
#Having add_more already = yes means that if the input below is yes, the loop repeats.
   add_more = input("Do you want to add another one? yes/no: ").lower()

#Filter
 elif choice == "2":
    if len(movies) == 0:
         print("No movies in the system yet!")
    else:
            min_score = float(input("Enter the minimum rating: "))
            max_score = float(input("Enter the maximum rating: "))
            print(f"\n--- Movies rated between {min_score} and {max_score} ---")
            
            found_match = False 

            # 2. Another For Each loop
            for movie in movies:
                
                if min_score <= movie["Rating"] <= max_score:
                    print(f"{movie['Name']} ({movie['Genre']}) - {movie['Rating']}")
                    found_match = True 
            
            # 4. Check the flag at the very end
            if found_match == False:
                print("No movies matched your filter criteria.")


 elif choice == "3":
        if len(movies) == 0:
            print("No movies in the system yet!")
        else:
            # 1.Make a list to count the genres/movie categories
            genre_counts = {}
            
            # 2.Yet another for each loop
            for movie in movies:
                #Current Genre
                current_genre = movie["Genre"] 
                
                # 3.Add exiting genre or check if it's there
                if current_genre in genre_counts:
                    genre_counts[current_genre] += 1  #Count it
                else:
                    genre_counts[current_genre] = 1   # Add the new genre to the dictionary
            
            # 4. Print the final tallies!
            print("\n--- Category Counts ---")
            for genre, count in genre_counts.items():
                print(f"{genre}: {count} movie(s)")
 elif choice == "4":
        if len(movies) == 0:
            print("No movies in the system yet!")
        else:
            # 1.Start with the first movie as a comparison tool
            best_movie = movies[0]
            worst_movie = movies[0]
            
            # Setup an accumulator to add up all the ratings for our average
            total_rating = 0 
            
            # 2. Loop through the list
            for movie in movies:
                
                # Best rating
                if movie["Rating"] > best_movie["Rating"]:
                    best_movie = movie
                
                # Worst rating
                if movie["Rating"] < worst_movie["Rating"]:
                    worst_movie = movie
                    
                # Running total
                total_rating += movie["Rating"]
            
            # 3. Calculating the Average (Total ratings / total movies)
            average_rating = total_rating / len(movies)
            
            # 4. Print results
            print("\n--- Rating Calculations ---")
            print(f"Best Movie: {best_movie['Name']} ({best_movie['Rating']})")
            print(f"Worst Movie: {worst_movie['Name']} ({worst_movie['Rating']})")

            print(f"Average Rating: {average_rating:.2f}")


 elif choice == "5":
     print(f"-----Printing Report----- ")
 
 else: 
     print("Error. Please pick an option! ")

#Summary Report after User exits
print("\n" + "=" * 50)
print("🎬 FINAL DATA SURVEY SUMMARY REPORT 🎬 ") #AI helped put the emojis
print("=" * 50)

if len(movies) == 0:
    print("No survey data was collected during this session.")
else:
    # 1.Movie total
    total_movies = len(movies)
    
    # 2.Summary
    best_summary = movies[0]
    worst_summary = movies[0]
    
    # 3.Movie list (total, even after user inputs)
    movie_names = [] 
    
    for movie in movies:
        movie_names.append(movie["Name"])
        
        # Check Best/Worst
        if movie["Rating"] > best_summary["Rating"]:
            best_summary = movie
        if movie["Rating"] < worst_summary["Rating"]:
            worst_summary = movie

    # According to AI: The .join() method is a slick way to print a list as a clean string separated by commas
    print(f"Total Movies Surveyed: {total_movies}")
    print(f"Movies in Collection: {', '.join(movie_names)}")
    print("-" * 50)
    print(f"Highest Rated: {best_summary['Name']} ({best_summary['Rating']})")
    print(f"Lowest Rated:  {worst_summary['Name']} ({worst_summary['Rating']})")

print("=" * 50)
print("Closing Program... Goodbye!")

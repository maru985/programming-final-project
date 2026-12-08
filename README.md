# Infinite Sidescroller

## Demo

Demo Video: https://youtu.be/jXsRLul3Sb4

## GitHub Repository

GitHub Repo: https://github.com/maru985/programming-final-project

## Description

I created an infinite sidescroller game as my final project. It's a 2D endless runner game created using Python and Pygame. The objective of the game is to survive for as long as possible while avoiding obstacles and collecting items to increase your score.

The player is represented by a green square and can move left and right using the arrow keys. The spacebar allows the player to jump over obstacles. The game uses gravity to bring the player back down after jumping.

As the player collects cyan-colored items, their score increases. The difficulty also increases as the score gets higher because the obstacles move faster. If the player collides with an obstacle, the game ends and displays the final score and highest score. The player can restart the game using the spacebar.

## Files
src/project.py: Contains the main game program

requirements.txt: Contains the third-party libraries needed to run the project

## Design Considerations
I designed the game to be simple to understand but increasingly challenging as the player progresses. I used different colors to identify the player, obstacles, and collectibles. 
The game uses random positioning for obstacles and collectibles to make each playthrough different. The obstacle speed increases based on the player's score to make it more challenging as it goes.

## Future Improvements
Some improvements I would like to make in the future include adding my own artwork for the player, obstacles, background, collectibles, etc. That was my original plan but proved harder than expected. Doing more research and giving myself more time would've allowed me to improve my final product.

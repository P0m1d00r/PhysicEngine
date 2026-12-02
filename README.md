# Assume No Friction
<p>
  <img src="assets/photos/mainGame.png" width="250">
  <img src="assets/photos/neonGame.png" width="250">
  <br>
  <img src="assets/photos/lavaGame.png" width="250">
  <img src="assets/photos/forestGame.png" width="250">
</p>

Assume no friction is a simple game built on the top of a custom **physic engine**.

In the game you need to manipulate the mass, shape and restitution of the player to beat the obstacles and reach the end of the map in the shortest time possible.

In the begining I was planning to create just physic engine but due to lack of visualization I decided to build sth playable.

The hardest part of the project was the physic engine itself, I've spent a lot of time besides the computer trying to understand how physic works.
And I always had a skill issue in physic which wasn't helping at all.

## How to play:
A/D - adding force left/right (you need to use the opposite key to stop due to lack of friction)

SPACE - jump 

Esc - open menu

In menu you can change some of the player properties:


<img src="assets/photos/settings.png" width="500">

  <b>Mass:</b> The more mass you have, the heavier things you can move. However, you jump lower and move slower (so you should gain speed before changing the mass).<br><br>
  <b>Restitution:</b> Restitution controls how much the player bounces off objects. Overall it's easier to move with low restitution, but sometimes a higher one is necessary.<br><br>
  <b>Mesh:</b> Mesh changes the shape of the player. Some obstacles are easier to beat as a rectangle and some as a circle. It's all up to you.


## Stack:
I was working in python. 
For visualization I was using pygame library.

## Requirements:
- Python 3.14+
- UV

## Running the game:
From the root directory of the project:

Install dependencies:
```bash
uv sync
```
Run main.py:
```bash
uv run main.py
```

## AI DISCLOSURE
I used AI to:
- physic: mostly research, learning and trying to understand how all that stuff works
- code: just finding bugs and sometimes to write single line (I haven't been using agents - all AI used were only web chatbots), overaly almost none of the code was written by AI
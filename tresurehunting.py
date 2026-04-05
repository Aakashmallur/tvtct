from panda3d.core import *
from direct.showbase.ShowBase import ShowBase
import random
import sys

class TreasureHuntVR(ShowBase):
    def __init__(self):
        ShowBase.__init__(self)

        # Enable VR if available
        try:
            self.vr = VR()
            if self.vr.initialize():
                print("VR initialized successfully!")
                self.vr.attach(self.cam, self.render)
            else:
                print("VR not available, running in window mode.")
        except:
            print("VR not supported, running in window mode.")

        # Set up the scene
        self.setup_scene()

        # Set up controls
        self.setup_controls()

        # Place treasure
        self.place_treasure()

        # Initial distance
        self.prev_distance = self.get_distance()

        # Task to check win condition
        self.taskMgr.add(self.check_win, "check_win")

    def setup_scene(self):
        # Create a simple ground plane
        self.ground = self.loader.loadModel("models/box")
        self.ground.setScale(50, 50, 0.1)
        self.ground.setPos(0, 0, -0.1)
        self.ground.setColor(0.5, 0.5, 0.5, 1)
        self.ground.reparentTo(self.render)

        # Create grid lines for reference
        for i in range(-25, 26, 5):
            # X lines
            line = LineSegs()
            line.setColor(0, 0, 0, 1)
            line.moveTo(i, -25, 0)
            line.drawTo(i, 25, 0)
            self.render.attachNewNode(line.create())

            # Y lines
            line = LineSegs()
            line.setColor(0, 0, 0, 1)
            line.moveTo(-25, i, 0)
            line.drawTo(25, i, 0)
            self.render.attachNewNode(line.create())

        # Set camera position
        self.cam.setPos(0, 0, 5)
        self.cam.lookAt(0, 0, 0)

    def setup_controls(self):
        self.accept("w", self.move_forward)
        self.accept("s", self.move_backward)
        self.accept("a", self.move_left)
        self.accept("d", self.move_right)
        self.accept("escape", sys.exit)

    def move_forward(self):
        self.cam.setY(self.cam.getY() + 1)
        self.give_hint()

    def move_backward(self):
        self.cam.setY(self.cam.getY() - 1)
        self.give_hint()

    def move_left(self):
        self.cam.setX(self.cam.getX() - 1)
        self.give_hint()

    def move_right(self):
        self.cam.setX(self.cam.getX() + 1)
        self.give_hint()

    def place_treasure(self):
        self.treasure = self.loader.loadModel("models/box")
        self.treasure.setScale(1, 1, 1)
        self.treasure.setColor(1, 1, 0, 1)  # Yellow treasure
        # Random position
        self.treasure_x = random.randint(-20, 20)
        self.treasure_y = random.randint(-20, 20)
        self.treasure.setPos(self.treasure_x, self.treasure_y, 0.5)
        self.treasure.reparentTo(self.render)

    def get_distance(self):
        cam_x, cam_y = self.cam.getX(), self.cam.getY()
        return ((cam_x - self.treasure_x)**2 + (cam_y - self.treasure_y)**2)**0.5

    def give_hint(self):
        current_distance = self.get_distance()
        if current_distance < self.prev_distance:
            print("Getting warmer!")
        elif current_distance > self.prev_distance:
            print("Getting colder!")
        else:
            print("Same distance.")
        self.prev_distance = current_distance

    def check_win(self, task):
        cam_x, cam_y = self.cam.getX(), self.cam.getY()
        if abs(cam_x - self.treasure_x) < 2 and abs(cam_y - self.treasure_y) < 2:
            print("Congratulations! You found the treasure!")
            self.treasure.setColor(0, 1, 0, 1)  # Green when found
            return task.done
        return task.cont

if __name__ == "__main__":
    app = TreasureHuntVR()
    app.run()

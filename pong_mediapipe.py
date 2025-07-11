import cv2
import mediapipe as mp
import pygame
import numpy as np
import sys

# Initialize MediaPipe Hands
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=2, min_detection_confidence=0.7)
mp_draw = mp.solutions.drawing_utils

# Initialize Pygame
pygame.init()
WIDTH, HEIGHT = 1280, 720
win = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("MediaPipe Pong")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)

# Game objects
PADDLE_WIDTH = 20
PADDLE_HEIGHT = 100
BALL_SIZE = 15
BALL_SPEED = 7

class Paddle:
    def __init__(self, x):
        self.x = x
        self.y = HEIGHT//2 - PADDLE_HEIGHT//2
        self.rect = pygame.Rect(self.x, self.y, PADDLE_WIDTH, PADDLE_HEIGHT)
        self.score = 0

    def draw(self):
        pygame.draw.rect(win, WHITE, self.rect)

    def move(self, y):
        self.y = min(max(y, 0), HEIGHT - PADDLE_HEIGHT)
        self.rect.y = self.y

    def ai_move(self, ball_y):
        # Simple AI movement
        target_y = ball_y - PADDLE_HEIGHT/2
        self.move(target_y)

class Ball:
    def __init__(self):
        self.reset()

    def reset(self):
        self.x = WIDTH//2
        self.y = HEIGHT//2
        self.dx = BALL_SPEED * (1 if np.random.random() < 0.5 else -1)
        self.dy = BALL_SPEED * (1 if np.random.random() < 0.5 else -1)
        self.rect = pygame.Rect(self.x, self.y, BALL_SIZE, BALL_SIZE)

    def move(self):
        self.x += self.dx
        self.y += self.dy
        self.rect.x = self.x
        self.rect.y = self.y

        # Wall collisions
        if self.y <= 0 or self.y >= HEIGHT - BALL_SIZE:
            self.dy *= -1

    def draw(self):
        pygame.draw.rect(win, WHITE, self.rect)

def main():
    # Create game objects
    left_paddle = Paddle(50)
    right_paddle = Paddle(WIDTH - 50 - PADDLE_WIDTH)
    ball = Ball()

    # Initialize webcam
    cap = cv2.VideoCapture(0)
    
    # Check if webcam is opened successfully
    if not cap.isOpened():
        print("Error: Could not open webcam")
        print("Game will run in AI mode (right paddle will be computer-controlled)")
        webcam_available = False
    else:
        webcam_available = True

    # Font for score display
    font = pygame.font.Font(None, 74)

    clock = pygame.time.Clock()
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False

        if webcam_available:
            success, image = cap.read()
            if success:
                # Flip the image horizontally for a later selfie-view display
                image = cv2.flip(image, 1)
                
                # Convert the BGR image to RGB
                image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
                
                # Process the image and detect hands
                results = hands.process(image_rgb)

                # Control paddles based on hand positions
                if results.multi_hand_landmarks:
                    for hand_idx, hand_landmarks in enumerate(results.multi_hand_landmarks):
                        # Draw hand landmarks on the image
                        mp_draw.draw_landmarks(image, hand_landmarks, mp_hands.HAND_CONNECTIONS)
                        
                        # Get y-coordinate of the middle finger tip
                        y_pos = hand_landmarks.landmark[mp_hands.HandLandmark.MIDDLE_FINGER_TIP].y
                        
                        # Scale the y position to the game window
                        scaled_y = y_pos * HEIGHT - PADDLE_HEIGHT/2
                        
                        # Determine which paddle to control based on x position
                        x_pos = hand_landmarks.landmark[mp_hands.HandLandmark.MIDDLE_FINGER_TIP].x
                        if x_pos < 0.5:
                            left_paddle.move(scaled_y)
                        else:
                            right_paddle.move(scaled_y)

                # Show webcam feed with hand tracking
                cv2.imshow('Hand Tracking', image)
                cv2.waitKey(1)
        
        # If webcam is not available or no hands detected, use AI for right paddle
        if not webcam_available or (webcam_available and not results.multi_hand_landmarks):
            right_paddle.ai_move(ball.y)

        # Update ball position
        ball.move()

        # Ball collision with paddles
        if ball.rect.colliderect(left_paddle.rect) or ball.rect.colliderect(right_paddle.rect):
            ball.dx *= -1

        # Scoring
        if ball.x <= 0:
            right_paddle.score += 1
            ball.reset()
        elif ball.x >= WIDTH:
            left_paddle.score += 1
            ball.reset()

        # Draw game
        win.fill(BLACK)
        left_paddle.draw()
        right_paddle.draw()
        ball.draw()

        # Draw scores
        left_score = font.render(str(left_paddle.score), True, WHITE)
        right_score = font.render(str(right_paddle.score), True, WHITE)
        win.blit(left_score, (WIDTH//4, 50))
        win.blit(right_score, (3*WIDTH//4, 50))

        pygame.display.flip()
        clock.tick(60)

    # Cleanup
    if webcam_available:
        cap.release()
        cv2.destroyAllWindows()
    pygame.quit()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nGame terminated by user")
        sys.exit(0)
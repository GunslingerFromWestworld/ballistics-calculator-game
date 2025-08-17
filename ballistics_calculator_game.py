import pygame
import math
import sys

# Initialize Pygame
pygame.init()

# Constants
WINDOW_WIDTH = 1200
WINDOW_HEIGHT = 700
GROUND_HEIGHT = 100
ARCHER_X = 100
ARCHER_Y = WINDOW_HEIGHT - GROUND_HEIGHT - 50

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
BROWN = (139, 69, 19)
GRAY = (128, 128, 128)
ORANGE = (255, 165, 0)
PURPLE = (128, 0, 128)
LIGHT_BLUE = (173, 216, 230)

class BallisticsCalculator:
    def __init__(self):
        self.gravity = 9.81  # m/s^2 (using real gravity for calculations)
        self.scale = 10  # pixels per meter for display
        
    def calculate_angles(self, initial_velocity, target_x, target_y, start_x=0, start_y=0):
        """
        Calculate the two possible launch angles to hit a target.
        Returns (low_angle, high_angle) in degrees, or None if impossible.
        
        Using the ballistics equation:
        tan(theta) = (v^2 +/- sqrt(v^4 - g(gx^2 + 2yv^2))) / (gx)
        """
        # Convert to relative coordinates
        dx = target_x - start_x
        dy = start_y - target_y  # Flip y because screen coordinates are inverted
        if dx <= 0:
            return None, None  # Can't shoot backwards or straight up
        v = initial_velocity
        g = self.gravity
        # Calculate discriminant
        discriminant = v**4 - g * (g * dx**2 + 2 * dy * v**2)
        if discriminant < 0:
            return None, None  # Target is unreachable with given velocity
        sqrt_discriminant = math.sqrt(discriminant)
        # Two possible angles
        angle1_rad = math.atan((v**2 - sqrt_discriminant) / (g * dx))
        angle2_rad = math.atan((v**2 + sqrt_discriminant) / (g * dx))
        # Convert to degrees
        angle1_deg = math.degrees(angle1_rad)
        angle2_deg = math.degrees(angle2_rad)
        # Return low angle first, then high angle
        if angle1_deg < angle2_deg:
            return angle1_deg, angle2_deg
        else:
            return angle2_deg, angle1_deg
        # Convert to relative coordinates
        dx = target_x - start_x
        dy = start_y - target_y  # Flip y because screen coordinates are inverted
        
        if dx <= 0:
            return None, None  # Can't shoot backwards or straight up
        
        v = initial_velocity
        g = self.gravity
        
        # Calculate discriminant
        discriminant = v**4 - g * (g * dx**2 + 2 * dy * v**2)
        
        if discriminant < 0:
            return None, None  # Target is unreachable with given velocity
        
        sqrt_discriminant = math.sqrt(discriminant)
        
        # Two possible angles
        angle1_rad = math.atan((v**2 - sqrt_discriminant) / (g * dx))
        angle2_rad = math.atan((v**2 + sqrt_discriminant) / (g * dx))
        
        # Convert to degrees
        angle1_deg = math.degrees(angle1_rad)
        angle2_deg = math.degrees(angle2_rad)
        
        # Return low angle first, then high angle
        if angle1_deg < angle2_deg:
            return angle1_deg, angle2_deg
        else:
            return angle2_deg, angle1_deg

class Arrow:
    def __init__(self, x, y, angle, velocity):
        self.start_x = x
        self.start_y = y
        self.x = x
        self.y = y
        self.angle = math.radians(angle)
        self.velocity = velocity
        
        # Physics (using real units, then scaling for display)
        self.velocity_x = velocity * math.cos(self.angle)
        self.velocity_y = -velocity * math.sin(self.angle)  # Negative for screen coordinates
        self.gravity = 9.81  # Real gravity
        self.time = 0
        self.dt = 0.016  # 60 FPS time step
        
        self.active = True
        self.trail = []
        
    def update(self):
        if not self.active:
            return
            
        # Store position for trail (convert to screen coordinates)
        screen_x = ARCHER_X + self.x * 10  # Scale factor
        screen_y = ARCHER_Y - self.y * 10  # Flip and scale
        self.trail.append((int(screen_x), int(screen_y)))
        if len(self.trail) > 100:
            self.trail.pop(0)
        
        # Update physics (in real units)
        self.time += self.dt
        self.x = self.velocity_x * self.time
        self.y = self.velocity_y * self.time + 0.5 * self.gravity * self.time**2
        
        # Check if arrow hits ground or goes off screen
        screen_x = ARCHER_X + self.x * 10
        screen_y = ARCHER_Y - self.y * 10
        
        if screen_y >= WINDOW_HEIGHT - GROUND_HEIGHT or screen_x > WINDOW_WIDTH or screen_x < 0 or self.y < -50:
            self.active = False
    
    def draw(self, screen):
        if not self.active and not self.trail:
            return
            
        # Draw trail
        for i, pos in enumerate(self.trail):
            alpha = int(255 * (i / len(self.trail)))
            color = (alpha, alpha // 2, 0)
            pygame.draw.circle(screen, color, pos, max(1, i // 5))
        
        # Draw arrow if still active
        if self.active:
            screen_x = int(ARCHER_X + self.x * 10)
            screen_y = int(ARCHER_Y - self.y * 10)
            
            if 0 <= screen_x <= WINDOW_WIDTH and 0 <= screen_y <= WINDOW_HEIGHT:
                pygame.draw.circle(screen, BROWN, (screen_x, screen_y), 4)
                
                # Current velocity for arrow direction
                current_vx = self.velocity_x
                current_vy = self.velocity_y + self.gravity * self.time
                
                if current_vx != 0 or current_vy != 0:
                    angle = math.atan2(-current_vy, current_vx)  # Flip vy for screen coords
                    tip_x = screen_x + 10 * math.cos(angle)
                    tip_y = screen_y + 10 * math.sin(angle)
                    pygame.draw.line(screen, RED, (screen_x, screen_y), (tip_x, tip_y), 3)

class BallisticsGame:
    def __init__(self):
        self.calculator = BallisticsCalculator()
        self.arrows = []
        self.font = pygame.font.Font(None, 28)
        self.small_font = pygame.font.Font(None, 20)
        self.input_font = pygame.font.Font(None, 32)
        
        # Input parameters
        self.initial_velocity = 50.0  # m/s
        self.target_x = 30.0  # meters from archer
        self.target_y = 0.0   # meters above archer level
        
        # Calculated angles
        self.low_angle = None
        self.high_angle = None
        self.calculate_angles()
        
        # Input mode
        self.input_mode = None  # 'velocity', 'target_x', 'target_y'
        self.input_text = ""
        
    def calculate_angles(self):
        """Calculate the required angles for current parameters"""
        self.low_angle, self.high_angle = self.calculator.calculate_angles(
            self.initial_velocity, self.target_x, self.target_y
        )
    
    def shoot_arrow(self, use_high_angle=False):
        """Shoot arrow with calculated angle"""
        angle = self.high_angle if use_high_angle else self.low_angle
        if angle is not None:
            arrow = Arrow(0, 0, angle, self.initial_velocity)
            self.arrows.append(arrow)
    
    def update(self):
        # Update arrows
        for arrow in self.arrows[:]:
            arrow.update()
            if not arrow.active and not arrow.trail:
                self.arrows.remove(arrow)
    
    def draw(self, screen):
        # Clear screen
        screen.fill(WHITE)
        
        # Draw ground
        pygame.draw.rect(screen, GREEN, (0, WINDOW_HEIGHT - GROUND_HEIGHT, WINDOW_WIDTH, GROUND_HEIGHT))
        
        # Draw archer
        pygame.draw.circle(screen, BLACK, (ARCHER_X, ARCHER_Y - 20), 8)  # Head
        pygame.draw.line(screen, BLACK, (ARCHER_X, ARCHER_Y - 12), (ARCHER_X, ARCHER_Y + 15), 3)  # Body
        pygame.draw.line(screen, BLACK, (ARCHER_X, ARCHER_Y - 5), (ARCHER_X - 12, ARCHER_Y + 8), 2)  # Left arm
        pygame.draw.line(screen, BLACK, (ARCHER_X, ARCHER_Y - 5), (ARCHER_X + 12, ARCHER_Y + 8), 2)  # Right arm
        pygame.draw.line(screen, BLACK, (ARCHER_X, ARCHER_Y + 15), (ARCHER_X - 8, ARCHER_Y + 30), 2)  # Left leg
        pygame.draw.line(screen, BLACK, (ARCHER_X, ARCHER_Y + 15), (ARCHER_X + 8, ARCHER_Y + 30), 2)  # Right leg
        
        # Draw target location
        target_screen_x = int(ARCHER_X + self.target_x * 10)
        target_screen_y = int(ARCHER_Y - self.target_y * 10)
        
        if 0 <= target_screen_x <= WINDOW_WIDTH and 0 <= target_screen_y <= WINDOW_HEIGHT:
            # Target bullseye
            pygame.draw.circle(screen, RED, (target_screen_x, target_screen_y), 25, 3)
            pygame.draw.circle(screen, WHITE, (target_screen_x, target_screen_y), 15, 2)
            pygame.draw.circle(screen, RED, (target_screen_x, target_screen_y), 8, 2)
            
            # Target coordinates
            coord_text = self.small_font.render(f"({self.target_x:.1f}m, {self.target_y:.1f}m)", True, BLACK)
            screen.blit(coord_text, (target_screen_x - 40, target_screen_y + 35))
        
        # Draw trajectory predictions
        if self.low_angle is not None:
            self.draw_trajectory_prediction(screen, self.low_angle, BLUE, "Low Angle")
        if self.high_angle is not None:
            self.draw_trajectory_prediction(screen, self.high_angle, PURPLE, "High Angle")
        
        # Draw arrows
        for arrow in self.arrows:
            arrow.draw(screen)
        
        # Draw UI
        y_offset = 10
        
        # Title
        title = self.font.render("BALLISTICS CALCULATOR", True, BLACK)
        screen.blit(title, (10, y_offset))
        y_offset += 35
        
        # Parameters
        params = [
            f"Initial Velocity: {self.initial_velocity:.1f} m/s",
            f"Target X: {self.target_x:.1f} m",
            f"Target Y: {self.target_y:.1f} m"
        ]
        
        for param in params:
            color = BLACK
            if self.input_mode == 'velocity' and 'Velocity' in param:
                color = RED
            elif self.input_mode == 'target_x' and 'Target X' in param:
                color = RED
            elif self.input_mode == 'target_y' and 'Target Y' in param:
                color = RED
                
            text = self.font.render(param, True, color)
            screen.blit(text, (10, y_offset))
            y_offset += 25
        
        y_offset += 10
        
        # Calculated angles
        if self.low_angle is not None and self.high_angle is not None:
            angle_text = [
                f"Low Angle: {self.low_angle:.1f} deg",
                f"High Angle: {self.high_angle:.1f} deg"
            ]
            for i, text in enumerate(angle_text):
                color = BLUE if i == 0 else PURPLE
                angle_surface = self.font.render(text, True, color)
                screen.blit(angle_surface, (10, y_offset))
                y_offset += 25
        else:
            impossible_text = self.font.render("TARGET UNREACHABLE!", True, RED)
            screen.blit(impossible_text, (10, y_offset))
            y_offset += 25
        
        # Input text
        if self.input_mode:
            input_surface = self.input_font.render(f"Enter {self.input_mode}: {self.input_text}", True, RED)
            screen.blit(input_surface, (10, y_offset + 10))
        
        # Controls
        controls = [
            "Controls:",
            "V - Set velocity",
            "X - Set target X",
            "Y - Set target Y", 
            "1 - Shoot low angle",
            "2 - Shoot high angle",
            "C - Clear arrows",
            "Q - Quit"
        ]
        
        control_y = WINDOW_HEIGHT - 180
        for i, control in enumerate(controls):
            color = BLACK if i == 0 else GRAY
            control_text = self.small_font.render(control, True, color)
            screen.blit(control_text, (10, control_y + i * 18))
        
        # Physics info
        physics_info = [
            "Ballistics Equation:",
            "tan(theta) = (v^2 +/- sqrt(v^4 - g(gx^2 + 2yv^2))) / (gx)",
            f"g = {self.calculator.gravity} m/s^2"
        ]
        
        info_y = 10
        for info in physics_info:
            info_text = self.small_font.render(info, True, BLUE)
            screen.blit(info_text, (WINDOW_WIDTH - 300, info_y))
            info_y += 20
    
    def draw_trajectory_prediction(self, screen, angle, color, label):
        """Draw predicted trajectory path"""
        points = []
        dt = 0.05
        v0 = self.initial_velocity
        angle_rad = math.radians(angle)
        
        vx = v0 * math.cos(angle_rad)
        vy = v0 * math.sin(angle_rad)
        
        for i in range(200):  # Calculate trajectory points
            t = i * dt
            x = vx * t
            y = vy * t - 0.5 * self.calculator.gravity * t**2
            
            screen_x = int(ARCHER_X + x * 10)
            screen_y = int(ARCHER_Y - y * 10)
            
            if screen_y >= WINDOW_HEIGHT - GROUND_HEIGHT or screen_x > WINDOW_WIDTH:
                break
                
            if screen_x >= 0:
                points.append((screen_x, screen_y))
        
        # Draw trajectory line
        if len(points) > 1:
            pygame.draw.lines(screen, color, False, points, 2)
            
            # Draw label
            if len(points) > 10:
                mid_point = points[len(points)//3]
                label_text = self.small_font.render(label, True, color)
                screen.blit(label_text, (mid_point[0], mid_point[1] - 20))
    
    def handle_input(self, event):
        if event.type == pygame.KEYDOWN:
            if self.input_mode:
                if event.key == pygame.K_RETURN:
                    # Process input
                    try:
                        value = float(self.input_text)
                        if self.input_mode == 'velocity' and value > 0:
                            self.initial_velocity = value
                        elif self.input_mode == 'target_x' and value > 0:
                            self.target_x = value
                        elif self.input_mode == 'target_y':
                            self.target_y = value
                        self.calculate_angles()
                    except ValueError:
                        pass
                    self.input_mode = None
                    self.input_text = ""
                elif event.key == pygame.K_ESCAPE:
                    self.input_mode = None
                    self.input_text = ""
                elif event.key == pygame.K_BACKSPACE:
                    self.input_text = self.input_text[:-1]
                else:
                    # Add character to input
                    if event.unicode.isprintable():
                        self.input_text += event.unicode
            else:
                if event.key == pygame.K_v:
                    self.input_mode = 'velocity'
                    self.input_text = str(self.initial_velocity)
                elif event.key == pygame.K_x:
                    self.input_mode = 'target_x'
                    self.input_text = str(self.target_x)
                elif event.key == pygame.K_y:
                    self.input_mode = 'target_y'
                    self.input_text = str(self.target_y)
                elif event.key == pygame.K_1:
                    self.shoot_arrow(use_high_angle=False)
                elif event.key == pygame.K_2:
                    self.shoot_arrow(use_high_angle=True)
                elif event.key == pygame.K_c:
                    self.arrows = []
                elif event.key == pygame.K_q:
                    return False
        return True

def main():
    screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    pygame.display.set_caption("Ballistics Calculator - Enter Target, Get Angle")
    clock = pygame.time.Clock()
    
    game = BallisticsGame()
    
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            else:
                if not game.handle_input(event):
                    running = False
        
        # Update game
        game.update()
        
        # Draw everything
        game.draw(screen)
        
        # Update display
        pygame.display.flip()
        clock.tick(60)
    
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()

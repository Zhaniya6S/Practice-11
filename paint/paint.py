"""
PAINT APP - Extended Version
Practice 11 Features:
1. Draw square
2. Draw right triangle
3. Draw equilateral triangle
4. Draw rhombus
"""

import pygame
import sys
import math

pygame.init()

WIDTH = 1000
HEIGHT = 700
TOOLBAR_HEIGHT = 90
CANVAS_HEIGHT = HEIGHT - TOOLBAR_HEIGHT

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
ORANGE = (255, 165, 0)
PURPLE = (128, 0, 128)
GRAY = (200, 200, 200)
DARK_GRAY = (100, 100, 100)
LIGHT_GRAY = (180, 180, 180)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Paint App - Extended Version")
clock = pygame.time.Clock()


class Button:
    def __init__(self, x, y, w, h, text, color, text_color=BLACK):
        self.rect = pygame.Rect(x, y, w, h)
        self.text = text
        self.color = color
        self.text_color = text_color
        self.selected = False
    
    def draw(self, surface):
        color = self.color
        if self.selected:
            color = (min(255, color[0] + 50), min(255, color[1] + 50), min(255, color[2] + 50))
        
        pygame.draw.rect(surface, color, self.rect)
        pygame.draw.rect(surface, BLACK, self.rect, 2)
        
        font = pygame.font.SysFont("Arial", 12)
        text_surf = font.render(self.text, True, self.text_color)
        text_rect = text_surf.get_rect(center=self.rect.center)
        surface.blit(text_surf, text_rect)
    
    def check_click(self, pos):
        return self.rect.collidepoint(pos)


class PaintApp:
    def __init__(self):
        self.screen = screen
        self.clock = clock
        
        self.drawing = False
        self.start_pos = None
        self.last_pos = None
        self.tool = "pen"
        self.color = BLACK
        self.brush_size = 5
        
        self.canvas = pygame.Surface((WIDTH, CANVAS_HEIGHT))
        self.canvas.fill(WHITE)
        
        self.create_buttons()
        self.running = True
    
    def create_buttons(self):
        btn_w = 60
        btn_h = 32
        y = CANVAS_HEIGHT + 8
        x = 10
        
        self.color_buttons = [
            Button(x, y, btn_w, btn_h, "Black", BLACK, WHITE),
            Button(x + btn_w + 5, y, btn_w, btn_h, "Red", RED),
            Button(x + (btn_w + 5) * 2, y, btn_w, btn_h, "Green", GREEN),
            Button(x + (btn_w + 5) * 3, y, btn_w, btn_h, "Blue", BLUE),
            Button(x + (btn_w + 5) * 4, y, btn_w, btn_h, "Yellow", YELLOW),
            Button(x + (btn_w + 5) * 5, y, btn_w, btn_h, "Orange", ORANGE),
            Button(x + (btn_w + 5) * 6, y, btn_w, btn_h, "Purple", PURPLE),
        ]
        
        tool_y = y + btn_h + 8
        
        self.tool_buttons = [
            Button(x, tool_y, btn_w, btn_h, "Pen", LIGHT_GRAY),
            Button(x + btn_w + 5, tool_y, btn_w, btn_h, "Rect", LIGHT_GRAY),
            Button(x + (btn_w + 5) * 2, tool_y, btn_w, btn_h, "Circle", LIGHT_GRAY),
            Button(x + (btn_w + 5) * 3, tool_y, btn_w, btn_h, "Eraser", LIGHT_GRAY),
        ]
        
        shape_x = x + (btn_w + 5) * 4 + 30
        
        self.shape_buttons = [
            Button(shape_x, tool_y, btn_w, btn_h, "Square", LIGHT_GRAY),
            Button(shape_x + btn_w + 5, tool_y, btn_w, btn_h, "R-Tri", LIGHT_GRAY),
            Button(shape_x + (btn_w + 5) * 2, tool_y, btn_w, btn_h, "E-Tri", LIGHT_GRAY),
            Button(shape_x + (btn_w + 5) * 3, tool_y, btn_w, btn_h, "Rhombus", LIGHT_GRAY),
        ]
        
        self.clear_btn = Button(WIDTH - 70, y, 60, btn_h, "Clear", DARK_GRAY, WHITE)
        self.size_minus_btn = Button(WIDTH - 120, tool_y, 40, btn_h, "-", DARK_GRAY, WHITE)
        self.size_plus_btn = Button(WIDTH - 70, tool_y, 40, btn_h, "+", DARK_GRAY, WHITE)
        
        self.info_x = WIDTH - 280
        self.info_w = 150
        
        self.tool_buttons[0].selected = True
    
    def draw_toolbar(self):
        pygame.draw.rect(self.screen, GRAY, (0, CANVAS_HEIGHT, WIDTH, TOOLBAR_HEIGHT))
        pygame.draw.line(self.screen, BLACK, (0, CANVAS_HEIGHT), (WIDTH, CANVAS_HEIGHT), 3)
        
        for btn in self.color_buttons:
            btn.draw(self.screen)
        for btn in self.tool_buttons:
            btn.draw(self.screen)
        for btn in self.shape_buttons:
            btn.draw(self.screen)
        
        self.clear_btn.draw(self.screen)
        self.size_minus_btn.draw(self.screen)
        self.size_plus_btn.draw(self.screen)
        
        info_y = CANVAS_HEIGHT + 45
        info_bg = pygame.Rect(self.info_x, info_y, self.info_w, 35)
        pygame.draw.rect(self.screen, DARK_GRAY, info_bg)
        pygame.draw.rect(self.screen, BLACK, info_bg, 2)
        
        font = pygame.font.SysFont("Arial", 13)
        
        tool_text = font.render(f"Tool: {self.tool}", True, WHITE)
        self.screen.blit(tool_text, (self.info_x + 8, info_y + 4))
        
        color_name = self.get_color_name()
        color_text = font.render(f"Color: {color_name}", True, self.color)
        self.screen.blit(color_text, (self.info_x + 8, info_y + 20))
        
        size_display_bg = pygame.Rect(WIDTH - 180, CANVAS_HEIGHT + 8, 100, 32)
        pygame.draw.rect(self.screen, DARK_GRAY, size_display_bg)
        pygame.draw.rect(self.screen, BLACK, size_display_bg, 2)
        size_text = font.render(f"Size: {self.brush_size}", True, WHITE)
        size_rect = size_text.get_rect(center=size_display_bg.center)
        self.screen.blit(size_text, size_rect)
    
    def get_color_name(self):
        colors = {
            BLACK: "Black", RED: "Red", GREEN: "Green", 
            BLUE: "Blue", YELLOW: "Yellow", ORANGE: "Orange", 
            PURPLE: "Purple"
        }
        return colors.get(self.color, "Color")
    
    def draw_on_canvas(self, pos):
        if self.tool == "pen":
            pygame.draw.circle(self.canvas, self.color, pos, self.brush_size)
        elif self.tool == "eraser":
            pygame.draw.circle(self.canvas, WHITE, pos, self.brush_size + 5)
    
    def draw_line(self, start, end):
        if self.tool == "pen":
            pygame.draw.line(self.canvas, self.color, start, end, self.brush_size * 2)
        elif self.tool == "eraser":
            pygame.draw.line(self.canvas, WHITE, start, end, (self.brush_size + 5) * 2)
    
    def draw_square(self, start, end):
        x1, y1 = start
        x2, y2 = end
        width = abs(x2 - x1)
        height = abs(y2 - y1)
        side = min(width, height)
        
        if x2 >= x1:
            x = x1
        else:
            x = x1 - side
        
        if y2 >= y1:
            y = y1
        else:
            y = y1 - side
        
        rect = pygame.Rect(x, y, side, side)
        pygame.draw.rect(self.canvas, self.color, rect, 3)
    
    def draw_right_triangle(self, start, end):
        x1, y1 = start
        x2, y2 = end
        points = [(x1, y1), (x2, y1), (x1, y2)]
        pygame.draw.polygon(self.canvas, self.color, points, 3)
    
    def draw_equilateral_triangle(self, start, end):
        x1, y1 = start
        x2, y2 = end
        side = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
        height = side * math.sqrt(3) / 2
        
        if y2 > y1:
            points = [(x1, y1), (x1 - side/2, y1 + height), (x1 + side/2, y1 + height)]
        else:
            points = [(x1, y1), (x1 - side/2, y1 - height), (x1 + side/2, y1 - height)]
        pygame.draw.polygon(self.canvas, self.color, points, 3)
    
    def draw_rhombus(self, start, end):
        x1, y1 = start
        x2, y2 = end
        center_x = (x1 + x2) // 2
        center_y = (y1 + y2) // 2
        points = [(center_x, y1), (x2, center_y), (center_x, y2), (x1, center_y)]
        pygame.draw.polygon(self.canvas, self.color, points, 3)
    
    def draw_shape(self, start, end):
        if self.tool == "rect":
            x1, y1 = start
            x2, y2 = end
            rect = pygame.Rect(min(x1, x2), min(y1, y2), abs(x2 - x1), abs(y2 - y1))
            pygame.draw.rect(self.canvas, self.color, rect, 3)
        elif self.tool == "circle":
            x1, y1 = start
            x2, y2 = end
            radius = int(((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5)
            pygame.draw.circle(self.canvas, self.color, start, radius, 3)
        elif self.tool == "square":
            self.draw_square(start, end)
        elif self.tool == "right_triangle" or self.tool == "R-Tri":
            self.draw_right_triangle(start, end)
        elif self.tool == "equilateral_triangle" or self.tool == "E-Tri":
            self.draw_equilateral_triangle(start, end)
        elif self.tool == "rhombus":
            self.draw_rhombus(start, end)
    
    def draw_shape_preview(self, start, end):
        if self.tool == "rect":
            x1, y1 = start
            x2, y2 = end
            rect = pygame.Rect(min(x1, x2), min(y1, y2), abs(x2 - x1), abs(y2 - y1))
            pygame.draw.rect(self.screen, self.color, rect, 3)
        elif self.tool == "circle":
            x1, y1 = start
            x2, y2 = end
            radius = int(((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5)
            pygame.draw.circle(self.screen, self.color, start, radius, 3)
        elif self.tool == "square":
            x1, y1 = start
            x2, y2 = end
            width = abs(x2 - x1)
            height = abs(y2 - y1)
            side = min(width, height)
            if x2 >= x1:
                x = x1
            else:
                x = x1 - side
            if y2 >= y1:
                y = y1
            else:
                y = y1 - side
            rect = pygame.Rect(x, y, side, side)
            pygame.draw.rect(self.screen, self.color, rect, 3)
        elif self.tool == "right_triangle" or self.tool == "R-Tri":
            x1, y1 = start
            x2, y2 = end
            points = [(x1, y1), (x2, y1), (x1, y2)]
            pygame.draw.polygon(self.screen, self.color, points, 3)
        elif self.tool == "equilateral_triangle" or self.tool == "E-Tri":
            x1, y1 = start
            x2, y2 = end
            side = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
            height = side * math.sqrt(3) / 2
            if y2 > y1:
                points = [(x1, y1), (x1 - side/2, y1 + height), (x1 + side/2, y1 + height)]
            else:
                points = [(x1, y1), (x1 - side/2, y1 - height), (x1 + side/2, y1 - height)]
            pygame.draw.polygon(self.screen, self.color, points, 3)
        elif self.tool == "rhombus":
            x1, y1 = start
            x2, y2 = end
            center_x = (x1 + x2) // 2
            center_y = (y1 + y2) // 2
            points = [(center_x, y1), (x2, center_y), (center_x, y2), (x1, center_y)]
            pygame.draw.polygon(self.screen, self.color, points, 3)
    
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                pos = event.pos
                
                for btn in self.color_buttons:
                    if btn.check_click(pos):
                        color_map = {
                            "Black": BLACK, "Red": RED, "Green": GREEN,
                            "Blue": BLUE, "Yellow": YELLOW, "Orange": ORANGE,
                            "Purple": PURPLE
                        }
                        self.color = color_map.get(btn.text, BLACK)
                        print(f"Color changed to: {btn.text}")
                
                for i, btn in enumerate(self.tool_buttons):
                    if btn.check_click(pos):
                        for b in self.tool_buttons:
                            b.selected = False
                        for b in self.shape_buttons:
                            b.selected = False
                        btn.selected = True
                        tools = ["pen", "rect", "circle", "eraser"]
                        self.tool = tools[i]
                        print(f"Tool changed to: {tools[i]}")
                
                shape_tools = ["square", "right_triangle", "equilateral_triangle", "rhombus"]
                shape_display = ["Square", "R-Tri", "E-Tri", "Rhombus"]
                for i, btn in enumerate(self.shape_buttons):
                    if btn.check_click(pos):
                        for b in self.shape_buttons:
                            b.selected = False
                        for b in self.tool_buttons:
                            b.selected = False
                        btn.selected = True
                        self.tool = shape_tools[i]
                        print(f"Tool changed to: {shape_display[i]}")
                
                if self.clear_btn.check_click(pos):
                    self.canvas.fill(WHITE)
                    print("Canvas cleared")
                
                if self.size_minus_btn.check_click(pos):
                    self.brush_size = max(1, self.brush_size - 1)
                    print(f"Brush size: {self.brush_size}")
                
                if self.size_plus_btn.check_click(pos):
                    self.brush_size = min(30, self.brush_size + 1)
                    print(f"Brush size: {self.brush_size}")
                
                if pos[1] < CANVAS_HEIGHT:
                    self.drawing = True
                    self.start_pos = pos
                    self.last_pos = pos
                    if self.tool in ["pen", "eraser"]:
                        self.draw_on_canvas(pos)
            
            elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
                if self.drawing and self.start_pos:
                    if self.tool not in ["pen", "eraser"]:
                        self.draw_shape(self.start_pos, event.pos)
                self.drawing = False
                self.start_pos = None
                self.last_pos = None
            
            elif event.type == pygame.MOUSEMOTION and self.drawing:
                pos = event.pos
                if pos[1] < CANVAS_HEIGHT:
                    if self.tool not in ["pen", "eraser"]:
                        pass
                    else:
                        if self.last_pos:
                            self.draw_line(self.last_pos, pos)
                        self.draw_on_canvas(pos)
                        self.last_pos = pos
    
    def draw(self):
        self.screen.blit(self.canvas, (0, 0))
        
        if self.drawing and self.start_pos and self.tool not in ["pen", "eraser"]:
            mouse_pos = pygame.mouse.get_pos()
            if mouse_pos[1] < CANVAS_HEIGHT:
                self.draw_shape_preview(self.start_pos, mouse_pos)
        
        self.draw_toolbar()
        pygame.display.flip()
    
    def run(self):
        print("\n" + "="*50)
        print("=== PAINT APP - EXTENDED ===")
        print("Tools: Pen, Rect, Circle, Eraser")
        print("NEW Shapes: Square, Right Triangle (R-Tri), Equilateral Triangle (E-Tri), Rhombus")
        print("Left click to draw, drag for shapes")
        print("Click Clear to reset canvas")
        print("Click +/- to change brush size")
        print("="*50 + "\n")
        
        while self.running:
            self.handle_events()
            self.draw()
            self.clock.tick(60)
        
        pygame.quit()
        sys.exit()


if __name__ == "__main__":
    app = PaintApp()
    app.run()
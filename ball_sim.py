import pygame
import sys
import math

pygame.init()

WIDTH, HEIGHT = 1422, 800
screen_center = [WIDTH // 2, HEIGHT // 2]
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Bouncing ball")

border_radius = 350
border_outline_width = 5

gravity = 0.25

ball_radius = 20
ball_outline_width = 5
ball_pos = screen_center.copy()
ball_color = pygame.Color(255, 255, 255)
ball_velocity = [-2, -10]
ball_acceleration = [0, gravity]

while True:
	for event in pygame.event.get():
		if event.type == pygame.QUIT:
			pygame.quit()
			sys.exit()
			

	ball_velocity[0] += ball_acceleration[0]	
	ball_velocity[1] += ball_acceleration[1]
	ball_pos[0] += ball_velocity[0]
	ball_pos[1] += ball_velocity[1]
	
	dx = ball_pos[0] - screen_center[0]
	dy = ball_pos[1] - screen_center[1]
	distance_from_center = math.sqrt(dx**2 + dy**2)

	
	if distance_from_center >= border_radius - ball_radius:
		normal = [dx / distance_from_center, dy / distance_from_center]
		dot_product = ball_velocity[0] * normal[0] + ball_velocity[1] * normal[1]
		reflection = [ball_velocity[0] - 2 * dot_product * normal[0], ball_velocity[1] - 2 * dot_product * normal[1]]
		ball_velocity = [reflection[0], reflection[1]]
		ball_pos[0] = screen_center[0] + (border_radius - ball_radius) * normal[0]
		ball_pos[1] = screen_center[1] + (border_radius - ball_radius) * normal[1]
		ball_radius += 3
		if ball_radius >= border_radius:
			pygame.quit()
			sys.exit()
	

	screen.fill((0, 0, 0))
	pygame.draw.circle(screen, (255, 255, 255), (screen_center[0], screen_center[1]), border_radius + border_outline_width)
	pygame.draw.circle(screen, (0, 0, 0), (screen_center[0], screen_center[1]), border_radius)
	
	ball_color.hsva = (0,100,40,100)
	pygame.draw.circle(screen, ball_color, (ball_pos[0], ball_pos[1]), ball_radius + ball_outline_width)
	ball_color.hsva = (0, 100, 90, 100)
	pygame.draw.circle(screen, ball_color, (ball_pos[0], ball_pos[1]), ball_radius + ball_outline_width)
	
	
	pygame.display.flip()
	
	pygame.time.Clock().tick(120)

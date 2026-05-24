from random import randint

import pygame as pg
from props.car import YellowCar,CopCar,Truck,Cone_obstacle
from collections import deque

# Road And Traffic
class Road:
    class Stripe:
        def __init__(self,x,y,width,height):
            self.x=x
            self.y=y
            self.width=width
            self.height=height

        def get_rect(self):
            return pg.Rect(self.x,self.y,self.width,self.height)
        
    def __init__(self,game):
        self.game=game
        self.left_boundary=175
        self.right_boundary=625
        self.stripe_width=10
        self.stripe_ht=20
        self.lane_width=(self.right_boundary-self.left_boundary)//3
        self.lanes=[(self.left_boundary,self.left_boundary+self.lane_width), (self.left_boundary+self.lane_width,self.left_boundary+2*self.lane_width), (self.left_boundary+2*self.lane_width,self.right_boundary)]
        self.stripes_for_lanes=[]
        for i in range(2):
            self.stripes_for_lanes.append(deque())
            for j in range(0,self.game.H,self.stripe_ht*2):
                self.stripes_for_lanes[-1].append(self.Stripe(self.lanes[i][1]-self.stripe_width//2,j,self.stripe_width,self.stripe_ht))       
    
    def road_movement_logic(self):
        for lane_stripes in self.stripes_for_lanes:
            for stripe in lane_stripes:
                stripe.y+=5
            if lane_stripes[-1].y>self.game.H:
                stripe=lane_stripes.pop()
                lane_stripes.appendleft(self.Stripe(stripe.x,0,self.stripe_width,self.stripe_ht))
    def road_render(self,screen):
        pg.draw.rect(screen,(50, 50, 50),pg.Rect(self.left_boundary,0,self.right_boundary-self.left_boundary,self.game.H))
        for lane_stripes in self.stripes_for_lanes:
            for stripe in lane_stripes:
                pg.draw.rect(screen,(255,255,255),stripe.get_rect()) 

class Traffic(Road):  
    def __init__(self,game):
        super().__init__(game)
        self.safe_distance=150
        self.traffic_cars=[YellowCar,CopCar,Truck]
        self.cars_for_lanes=[]
        self.cones_for_lanes=[]
        self.start_time=pg.time.get_ticks()
        self.spawn_interval=2000  # milliseconds
        for lane in self.lanes:
            self.cars_for_lanes.append(deque())
        for i in range(2):
            self.cones_for_lanes.append(deque())
    
    def try_spawn_cone(self):
        lane_index = randint(0,1)
        lane_queue = self.cones_for_lanes[lane_index]
        can_spawn = False

        if len(lane_queue) == 0:
            can_spawn = True
        else:
            first_cone = lane_queue[0]

            if first_cone.y > self.safe_distance:
                can_spawn = True

        if can_spawn:
            lane = self.lanes[lane_index+1]
            x = (lane[0])
            new_cone = Cone_obstacle(x, -100)
            lane_queue.appendleft(new_cone)

    def try_spawn_car(self):
        lane_index = randint(0, 2)
        lane_queue = self.cars_for_lanes[lane_index]
        can_spawn = False

        if len(lane_queue) == 0:
            can_spawn = True
        else:
            first_car = lane_queue[0]

            if first_car.y > self.safe_distance:
                can_spawn = True

        if can_spawn:
            car_cls = self.traffic_cars[randint(0,2)]
            lane = self.lanes[lane_index]
            x = (lane[0] + lane[1]) // 2
            new_car = car_cls(x, -100)
            lane_queue.appendleft(new_car)

    def check_collision(self, player, car):
        player_rect = player.get_rect()
        car_rect = car.get_rect()

        if player_rect.colliderect(car_rect):
            return True
        return False

    def movement_logic(self):
        self.road_movement_logic()
        if pg.time.get_ticks() - self.start_time > self.spawn_interval:  # Spawn a new car every second
            self.try_spawn_car()
            self.try_spawn_cone()
            self.start_time = pg.time.get_ticks()  # Reset the timer

        for lane_queue in self.cars_for_lanes:
            for traffic_car in lane_queue:
                traffic_car.y+=traffic_car.speed
                
                if self.check_collision(self.game.car, traffic_car):
                    self.game.change_state("gameover")
                    return
            if len(lane_queue)>0 and lane_queue[-1].y>self.game.H+10:
                lane_queue.pop()
        
        for lane_queue in self.cones_for_lanes:
            for cone in lane_queue:
                cone.y+=cone.speed

                if self.check_collision(self.game.car, cone):
                    self.game.change_state("gameover")
                    return
            if len(lane_queue)>0 and lane_queue[-1].y>self.game.H+10:
                lane_queue.pop()

    def render(self,screen):
        self.road_render(screen)
        for lane_queue in self.cars_for_lanes:
            for car in lane_queue:
                # pg.draw.rect(self.game.screen, (255, 0, 0), car.get_rect())
                car.render(screen)
        for lane_queue in self.cones_for_lanes:
            for cone in lane_queue:
                # pg.draw.rect(self.game.screen, (255, 0, 0), cone.get_rect())
                cone.render(screen)
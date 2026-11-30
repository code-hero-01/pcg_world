from pcg import World, WorldConfig
from knowledge import WorldKG
from translator import Translator
from planner import Planner
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
import primitives as primitives
from primitives import TaskType
from validator import WorldValidator


class Controller:
    def __init__(self, world : World, kg : WorldKG, translator : Translator | None = None, log_callback = None):
        self.world = world
        self.kg = kg
        self.translator = translator if translator is not None else Translator(kg)

        self.log_callback = log_callback

    def _log(self, message: str):
        print(message)
        if self.log_callback:
            self.log_callback(message)

    def execute_plan(self) -> World:
        self.translator.translate()

        planner = Planner(self.translator)  
        planner.generate_plan()

        self.plan = planner.plan
        
        for task in self.plan:
            self._log(f"Executing {task.task_id}")
            
            if task.task_type == TaskType.GENERATE_TERRAIN:
                self.world.generate_terrain()
            elif task.task_type == TaskType.GENERATE_ENTITY:
                if task.task_id == "task:biomes":
                    self.world.create_biomes()
                elif task.task_id == "task:rivers":
                    self.world.generate_rivers()
                else:
                    self.world.spawn_entity(task.entity, task.constraints)
            elif task.task_type == TaskType.GENERATE_CONNECTION:
                self.world.generate_connection(task.constraints[0])

        self._log("Generation complete")
        return self.world

    def display(self):
        colors = ListedColormap([
            "#2180c0",  # OCEAN
            "#e2ca9c",  # BEACH
            "#d1a95f",  # DESERT
            "#759e16",  # GRASSLAND
            "#177a17",  # FOREST
            "#255803",  # SWAMP
            "#915D1B",  # ROCKY_MOUNTAIN
            "#A3BAC9",  # TUNDRA
            "white"       # SNOWY_MOUNTAIN
        ])

        plt.imshow(self.world.biomes, cmap=colors)
    
        for river in self.world.rivers_paths:
            x = [point[0] for point in river]
            y = [point[1] for point in river]
    
            plt.plot(x, y, color="steelblue", linewidth=2, zorder= 2)

        for key, road in self.world.road_coords.items():
            x = [point[0] for point in road]
            y = [point[1] for point in road]
            
            plt.plot(x, y, color="#edd4a5", linewidth=2, zorder= 3)
    
    
        # village_count = 10
        # for _ in range(village_count):
        #     location = world.choose_location(located_in= ontology.Biome.GRASSLAND, located_near= [(ontology.NaturalFeature.RIVER, 5, 30)])
        #     world.place_entity(ontology.Location.VILLAGE, location)
        
        markers = ['o', 's', '^', 'D', 'v', '*']
        i = 0
        for entity in self.translator.spawnable_entities:
            coords = np.argwhere(self.world.entities == entity)
            y_indices = coords[:, 0]
            x_indices = coords[:, 1]

          
            plt.scatter(
                x_indices, 
                y_indices, 
                marker= markers[i % len(markers)], 
                color= "gold", 
                edgecolors= "black", 
                s= 25,
                label= entity,
                zorder= 4
            )
    
            i += 1
    
        plt.legend(
            bbox_to_anchor=(1.02, 1),
            loc="upper left",
            fontsize=8
        )
        
        plt.show()

    def validate(self):
        validator = WorldValidator(self.world, self.kg, self.translator)
        validator.validate()
        validator.generate_report()
            

if __name__ == "__main__":
    seed = 42
    config = WorldConfig(height = 1000, width = 1000)    
    world = World(config, seed)

    kg = WorldKG()
    kg.load_graph("data/world_knowledge.json")

    controller = Controller(world, kg)
    controller.execute_plan()


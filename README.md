# 2D procedural world generation, from knowledge graph and semantic constraints
<img width="940" height="504" alt="image" src="https://github.com/user-attachments/assets/84851b4d-5b23-4837-9b6d-5d768f666170" />

## pipeline:
<img width="370" height="907" alt="image" src="https://github.com/user-attachments/assets/f6e5ed3f-74c2-4b3a-aa11-5903ae138664" />

## knowledge graph and ontology:
- ontology defines entities and relation types
- entity scope: class/instance
- entity types: village, port, city, mine
- relationship types: located_in, located_near, avoids, , connects_to, trades_with
- networkx multi directed graph: nodes - entities, edges - relationships
<img width="1718" height="1125" alt="image" src="https://github.com/user-attachments/assets/1eb075a8-cf7b-4bd5-8f4b-112397fcf8df" />

## translator 
- reads knowledge graph
- resolves entity and relation scopes
- converts relationship types into composable semantic constraints: region_constraint, proximity_constraint, connection_constraint

## planner
- creates generation tasks
- creates directed graph: nodes - tasks, edges - dependencies
- breaks cycles by edge removal
- priority score is assigned to each task based on its associated constraints
- lexicographical topological sort to create a generation plan, break ties by priority scores

## generation
- terrain: 2D elevation map from fractal perlin noise - combine a low frequency continental noise with high frequency detail noise 
- moisture: fractal perlin noise
- biomes: classify based on height and moisture
- rivers: A* with heuristic rewarding downhill traversal, punishing uphill
- roads: A* with heuristic punishing steep elevation change
<img width="864" height="870" alt="image" src="https://github.com/user-attachments/assets/c0ee424a-1443-4470-a323-4c19c84650a0" />


## GUI
- dearPyGui GUI to view world and graph editor
- rendering:
  - toggleable layered textures (terrain, moisture, biomes, rivers, entities, roads)
  - lambertian lighting

## Validation
- validate generated world against the knowledge graph spec





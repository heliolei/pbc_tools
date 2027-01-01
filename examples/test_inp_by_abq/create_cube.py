"""Abaqus CAE script: generate a 20x20x20 C3D8R cube mesh for PBC testing.

Usage (from project root):
    cd examples/test_inp_by_abq && abaqus cae noGUI=create_cube.py

Output: pbc_test_raw.inp in the current working directory.
"""
from abaqus import *
from abaqusConstants import *
import mesh

# Parameters
CUBE_SIZE = 1.0    # mm
NUM_ELEM  = 20     # elements per direction
JOB_NAME  = 'pbc_test_raw'

model = mdb.Model(name='Model-1')

# --- Geometry: cube ---
sketch = model.ConstrainedSketch(name='cube_profile', sheetSize=CUBE_SIZE * 2.0)
sketch.rectangle(point1=(0.0, 0.0), point2=(CUBE_SIZE, CUBE_SIZE))
part = model.Part(name='Part-1', dimensionality=THREE_D, type=DEFORMABLE_BODY)
part.BaseSolidExtrude(sketch=sketch, depth=CUBE_SIZE)

# --- Material: simple steel ---
material = model.Material(name='Steel')
material.Elastic(table=((210000.0, 0.3),))

# --- Section ---
model.HomogeneousSolidSection(name='Section-1', material='Steel', thickness=None)
region = part.Set(cells=part.cells, name='AllCells')
part.SectionAssignment(region=region, sectionName='Section-1', offset=0.0,
                       offsetType=MIDDLE_SURFACE, offsetField='',
                       thicknessAssignment=FROM_SECTION)

# --- Assembly ---
assembly = model.rootAssembly
assembly.DatumCsysByDefault(CARTESIAN)
instance = assembly.Instance(name='Part-1-1', part=part, dependent=ON)

# --- Mesh ---
elemType = mesh.ElemType(elemCode=C3D8R, elemLibrary=STANDARD)
part.setElementType(regions=(part.cells,), elemTypes=(elemType,))
seed_size = CUBE_SIZE / NUM_ELEM
part.seedPart(size=seed_size, deviationFactor=0.1, minSizeFactor=0.1)
part.generateMesh()

# --- Write input file ---
assembly.regenerate()
job = mdb.Job(name=JOB_NAME, model='Model-1',
              description='PBC test cube %dx%dx%d' % (NUM_ELEM, NUM_ELEM, NUM_ELEM))
job.writeInput()
print('Input file written: %s.inp' % JOB_NAME)
print('Nodes: %d, Elements: %d' % (len(part.nodes), len(part.elements)))

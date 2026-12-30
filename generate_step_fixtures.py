"""Generate original synthetic STEP inputs; requires CadQuery, not Zentreks."""
import hashlib
import json
import pathlib

import cadquery as cq

ROOT = pathlib.Path(__file__).resolve().parent
DEST = ROOT / "regenerated-fixtures"
DEST.mkdir(exist_ok=True)
fixtures = [
    ("thin-wall-sleeve", "60 mm OD, 59.6 mm ID, 40 mm long; 0.2 mm nominal radial wall",
     cq.Workplane("XY").circle(30).circle(29.8).extrude(40)),
    ("tangent-fillet-block", "60 x 40 x 12 mm body, R5 vertical edge fillets",
     cq.Workplane("XY").box(60, 40, 12).edges("|Z").fillet(5)),
    ("boolean-perforated-plate", "100 x 70 x 12 mm plate; 20 through holes, intersecting central slot and bore",
     cq.Workplane("XY").box(100, 70, 12)
       .faces(">Z").workplane().pushPoints([(x,y) for x in (-40,-20,0,20,40) for y in (-24,-8,8,24)]).hole(6)
       .faces(">Z").workplane().slot2D(56, 11, angle=0).cutThruAll()
       .faces(">Z").workplane().hole(20)),
]
records=[]
for name, description, model in fixtures:
    file=DEST/(name+".step")
    cq.exporters.export(model, str(file), exportType="STEP")
    restored=cq.importers.importStep(str(file))
    original=model.val()
    solid=restored.val()
    assert solid.isValid() and len(restored.solids().vals())==1, name
    assert abs(solid.Volume()-original.Volume()) < max(1e-6, abs(original.Volume())*1e-9), name
    bounds=solid.BoundingBox()
    records.append({"file":file.name,"description":description,"sha256":hashlib.sha256(file.read_bytes()).hexdigest(),
                    "bytes":file.stat().st_size,"units":"mm","solids":1,
                    "reference_volume_mm3":solid.Volume(),"reference_surface_area_mm2":solid.Area(),
                    "reference_bbox_mm":[bounds.xlen,bounds.ylen,bounds.zlen],
                    "reference_valid":True,"reference_engine":"CadQuery / Open CASCADE",
                    "zentreks_import_result":"not yet tested","negk_solve_time_ms":None})
(DEST/"manifest.json").write_text(json.dumps({"generator":f"CadQuery {cq.__version__}","scope":"Synthetic benchmark inputs; STEP export and reimport independently checked using CadQuery/Open CASCADE. No Zentreks result is claimed.","fixtures":records},indent=2)+"\n")
print(f"Generated and re-imported {len(records)} valid single-solid STEP fixtures.")

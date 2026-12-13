import LightBridges.FourDoors

-- A zero-crossing table at incidence one would exclude an all-crossing
-- table at the same incidence if the count uniquely determined the pairs.
example : LightBridges.FourDoors.Fits 1 1 1 1 1 1 1 0 →
    ¬ LightBridges.FourDoors.Fits 1 1 1 1 1 1 1 1 := by
  rw [LightBridges.FourDoors.fits_iff, LightBridges.FourDoors.fits_iff]
  norm_num

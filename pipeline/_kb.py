import sys; sys.path.insert(0,'.')
import lib, json
lib.log=print
print("clips per video:", lib.kling_budget_clips())

import pandas as pd
import numpy as np

JOB_TYPES = ["ci_cd","batch","ml_training"]
USER_REGIONS = ["US","EU","IN"]

def generate_workload(n_jobs):

    jobs=[]

    for i in range(n_jobs):

        job_type=np.random.choice(JOB_TYPES)

        if job_type=="ci_cd":
            runtime=np.random.randint(5,20)
            cpu=1
            mem=np.random.randint(1,4)
            delay=0
            priority="high"

        elif job_type=="batch":
            runtime=np.random.randint(20,60)
            cpu=np.random.randint(2,4)
            mem=np.random.randint(4,8)
            delay=60
            priority="medium"

        else:
            runtime=np.random.randint(60,180)
            cpu=np.random.randint(4,8)
            mem=np.random.randint(8,16)
            delay=120
            priority="low"

        arrival=np.random.randint(0,720)

        jobs.append({

            "job_id":i,
            "arrival_time":arrival,
            "runtime":runtime,
            "cpu_request":cpu,
            "memory_request":mem,
            "job_type":job_type,
            "priority":priority,
            "user_region":np.random.choice(USER_REGIONS),
            "max_delay":delay,
            "deadline":arrival+runtime+delay,
            "instance_num":np.random.randint(1,4),
            "data_region":np.random.choice(USER_REGIONS)

        })

    df=pd.DataFrame(jobs)

    return df.sort_values("arrival_time")
import pandas as pd
from datetime import datetime

from workload.generate_workload import generate_workload
from scheduler.emulator import Emulator
from scheduler import policies


def run_policy(emulator,workload,policy):

    region_counts={}
    job_types={}
    results=[]

    for _,job in workload.iterrows():

        arrival=job["arrival_time"]
        hour=int(arrival//60)

        metrics=[]

        for region in emulator.regions:

            emulator.release_finished_jobs(region,arrival)

            used=emulator.used_capacity(region)

            if used+job["cpu_request"]>emulator.capacity[region]:
                continue

            carbon=(job["cpu_request"]*
                    job["runtime"]/60*
                    emulator.carbon(region,hour))

            cost=(job["cpu_request"]*
                  job["runtime"]/60*
                  emulator.cost_rate(region))

            latency=emulator.latency(job["user_region"],region)

            metrics.append({
                "region":region,
                "carbon":carbon,
                "cost":cost,
                "latency":latency
            })

        if not metrics:
            continue

        chosen=policy(metrics)

        emulator.schedule_job(
            chosen["region"],
            arrival,
            job["cpu_request"],
            job["runtime"]
        )

        region=chosen["region"]

        region_counts[region]=region_counts.get(region,0)+1

        jt=job["job_type"]

        if jt not in job_types:
            job_types[jt]={}

        job_types[jt][region]=job_types[jt].get(region,0)+1

        results.append(chosen)

    df=pd.DataFrame(results)

    if df.empty:
        return 0,0,0,{"region_counts":{}, "job_types":{}}

    stats={
        "region_counts":region_counts,
        "job_types":job_types
    }

    return df["carbon"].sum(),df["cost"].sum(),df["latency"].mean(),stats


def main():

    forecast=pd.read_csv("data/carbon_forecast.csv")
    cost=pd.read_csv("data/cost.csv")
    latency=pd.read_csv("data/latency_matrix.csv")
    capacity=pd.read_csv("data/datacenter_capacity.csv")

    n=int(input("Enter number of jobs: "))

    workload=generate_workload(n)

    ts=datetime.now().strftime("%Y%m%d_%H%M%S")

    workload_file=f"data/workload_{n}_{ts}.csv"

    workload.to_csv(workload_file,index=False)

    print("\nWorkload saved:",workload_file)

    policies_list={
        "carbon":policies.carbon_first,
        "cost":policies.cost_first,
        "latency":policies.latency_first,
        "hybrid":lambda m:policies.hybrid_policy(m,0.6,0.25,0.15)
    }

    results_summary=[]

    print("\nPolicy Detailed Results\n")

    for name,policy in policies_list.items():

        emulator=Emulator(forecast,cost,latency,capacity)

        carbon,cost,lat,stats=run_policy(
            emulator,
            workload,
            policy
        )

        results_summary.append({
            "policy":name,
            "carbon":carbon,
            "cost":cost,
            "latency":lat
        })

        print(f"\nPolicy: {name}")
        print("Carbon:",round(carbon,2))
        print("Cost:",round(cost,2))
        print("Latency:",round(lat,2))

        print("\nRegion Distribution")

        for r,c in stats["region_counts"].items():
            print(f"{r}: {c}")

        print("\nJob Type Distribution")

        for jt,regions in stats["job_types"].items():

            print(jt)

            for r,c in regions.items():
                print(f"  {r}: {c}")

        print("\n"+"="*60)

    summary_df=pd.DataFrame(results_summary)

    print("\n\nFINAL POLICY COMPARISON TABLE\n")

    print(summary_df.to_string(index=False,
        formatters={
            "carbon":"{:.2f}".format,
            "cost":"{:.2f}".format,
            "latency":"{:.2f}".format
        }
    ))


if __name__=="__main__":
    main()
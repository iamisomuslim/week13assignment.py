#Variant3
# Employee Performance Log Analyser
def performance_log_report(input_path,output_path, threshold):
    collected = []
    with open(input_path, 'r') as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            name, values = line.split("|")
            splitted_value = values.split(",")
            floated_values = [float(value.strip()) for value in splitted_value]
            avg_value = round(sum(floated_values)/len(floated_values), 1)
            max_value = max(floated_values)
            min_value = min(floated_values)
            collected.append({"name": name, "average": avg_value, "max": max_value, "min": min_value})
        records = len(collected)
        averages = [r.get("average") for r in collected]
        total_avg = round(sum(averages)/records, 1)
        highest_avg = max(averages)
        lowest_avg = min(averages)
        threshold = float(threshold)
        qualified_records = [average for average in averages if average>=threshold]
        collected.sort(key = lambda x: x["average"], reverse=True)
        count = len(qualified_records)
        top_employee = f"{collected[0]["name"]} ({highest_avg})"
        lowest_employee = f"{collected[-1]["name"]} ({lowest_avg})"
        report = ["Performance Report\n",
        "=========================\n"]
        for employee in collected:
            report.append(f"{employee['name']}: avg={employee["average"]} best={employee["max"]} worst={employee["min"]}\n")
        report.append("\n")
        report.append(f"Team Average:   {total_avg}\n")
        report.append(f"Top Performer:  {top_employee}\n")
        report.append(f"Needs Support:  {lowest_employee}\n")
        report.append(f"On Target ({threshold}+):   {count}/{records}\n")
        with open(output_path, "w") as nf:
            nf.writelines(report)          
        return {
           "employees": records,
           "team_avg":  total_avg,
           "top":       top_employee,
           "lowest":    lowest_employee,
           "on_target": count
        }
result = performance_log_report("performance.txt", "perf_report.txt", "75")
print(result)
result1 = performance_log_report("performance2.txt", "perf_report2.txt", "80")
print(result1)
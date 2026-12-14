ROOT = Path(
    os.environ.get("LLMDATA_PIPELINES_DIR", "pipelines")
)
UNTIL = os.environ.get("LLMDATA_UNTIL") or None
PROFILE = os.environ.get("LLMDATA_PROFILE") or None
PYTHON = os.environ.get(
    "LLMDATA_PYTHON", "/opt/venv/bin/python"
)
ENV = {
    "LLMDATA_RUN_ID": "{{ run_id }}",
    "LLMDATA_TRY": "{{ ti.try_number }}",
    "LLMDATA_CONF": "{{ dag_run.conf | tojson }}",
}


def build(name: str) -> DAG | None:
    stages = spec.load(ROOT, name, UNTIL, PROFILE)
    if not stages:
        return None
    rules = spec.policy(ROOT, UNTIL)
    start = datetime(2026, 1, 1, tzinfo=UTC)
    dag = DAG(
        name, schedule=None, start_date=start, max_active_runs=1
    )
    tasks = [
        BashOperator(
            task_id=stage.name,
            dag=dag,
            bash_command=f"{PYTHON} -m llmdata.pipeline stage"
            f" {name} {stage.name}",
            env=ENV,
            append_env=True,
            retries=rules.retries,
            retry_delay=timedelta(seconds=rules.retry_delay_s),
            execution_timeout=timedelta(
                seconds=rules.timeout_s
            ),
        )
        for stage in stages
    ]
    chain(*tasks)
    return dag


for _name in spec.pipelines(ROOT):
    # None when a pipeline is empty
    globals()[_name] = build(_name)

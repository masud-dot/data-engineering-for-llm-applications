def build(name: str, cron: str, conf: dict[str, object]) -> DAG:
    dag = DAG(
        f"schedule__{name}",
        schedule=cron,
        start_date=datetime(2026, 1, 1, tzinfo=UTC),
        catchup=False,  # one run catches up
        max_active_runs=1,
        is_paused_upon_creation=True,
    )
    TriggerDagRunOperator(
        task_id="trigger", dag=dag,
        trigger_dag_id=name, conf=conf
    )
    return dag


for _name, _rule in spec.policy(ROOT, UNTIL).schedules.items():
    _dag = build(
        _name, _rule["cron"], dict(_rule.get("conf", {}))
    )
    globals()[_dag.dag_id] = _dag

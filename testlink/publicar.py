import argparse
from html import escape
import json
import os
from pathlib import Path
from xmlrpc.client import ServerProxy

from casos import CASES

ROOT = Path(__file__).resolve().parent


def api_call(api, key, method, **params):
    result = getattr(api.tl, method)({"devKey": key, **params})
    if isinstance(result, list) and result:
        result = result[0]
    if not isinstance(result, dict) or "code" in result or result.get("status") is False:
        raise RuntimeError(f"{method}: {result}")
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("prefix")
    parser.add_argument("--results", type=Path)
    args = parser.parse_args()
    url = os.environ.get("TESTLINK_URL", "http://127.0.0.1:8766/lib/api/xmlrpc/v1/xmlrpc.php")
    key = os.environ["TESTLINK_KEY"]
    author = os.environ.get("TESTLINK_AUTHOR", "admin")
    state_file = ROOT / f".testlink-{args.prefix}.json"
    with ServerProxy(url) as api:
        def call(method, **params):
            return api_call(api, key, method, **params)
        if state_file.exists():
            state = json.loads(state_file.read_text(encoding="utf-8"))
        else:
            project = f"WebCom Parte II {args.prefix}"
            project_id = int(call("createTestProject", testprojectname=project, testcaseprefix=args.prefix)["id"])
            suite_id = int(call("createTestSuite", testprojectid=project_id, testsuitename="Casos manuais WebCom",
                                details="16 casos concretos, quatro por requisito.")["id"])
            plan_id = int(call("createTestPlan", testprojectname=project, testplanname="Aceitação WebCom")["id"])
            build_id = int(call("createBuild", testplanid=plan_id, buildname="WebCom-2026-12")["id"])
            state = dict(projeto=project, id_projeto=project_id, id_suite=suite_id,
                         id_plano=plan_id, id_build=build_id, casos={})
        for order, (code, title, pre, steps, automated) in enumerate(CASES, 1):
            if code in state["casos"]:
                continue
            def encode_steps():
                return [dict(step_number=index, actions=escape(action), expected_results=escape(expected),
                             execution_type=1) for index, (action, expected) in enumerate(steps, 1)]
            created = call("createTestCase", testprojectid=state["id_projeto"], testsuiteid=state["id_suite"],
                           testcasename=f"{code} · {title}", authorlogin=author,
                           summary=escape("Coberto também por Cypress." if automated else "Roteiro manual."),
                           preconditions=escape(pre), steps=encode_steps(), executiontype=1)
            external = f"{args.prefix}-{created['additionalInfo']['external_id']}"
            call("addTestCaseToTestPlan", testprojectid=state["id_projeto"], testplanid=state["id_plano"],
                 testcaseexternalid=external, version=1, executionorder=order)
            state["casos"][code] = {"caso_testlink": external}
            state_file.write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")
        if args.results:
            for code, result in json.loads(args.results.read_text(encoding="utf-8")).items():
                item = state["casos"][code]
                params = dict(testcaseexternalid=item["caso_testlink"], testplanid=state["id_plano"])
                if "id_execucao" not in item:
                    call("reportTCResult", **params, buildid=state["id_build"],
                         status=result["status"], notes=result["nota"])
                    actual = call("getLastExecutionResult", **params)
                    if actual["status"] != result["status"]:
                        raise RuntimeError(f"Status divergente para {code}")
                    item.update(id_execucao=actual["id"], **result)
                    state_file.write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")
        (ROOT / "registro.json").write_text(json.dumps(state, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"{state['projeto']}: {len(state['casos'])} casos cadastrados")


if __name__ == "__main__":
    main()

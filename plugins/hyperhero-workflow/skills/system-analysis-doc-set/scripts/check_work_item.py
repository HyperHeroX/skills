"""核對工程工作紀錄、需求覆蓋與各階段的證據類型。"""
import argparse
import json
from pathlib import Path
import sys

CATEGORIES = {f"UX-{n:02}" for n in range(1, 8)} | {f"BE-{n:02}" for n in range(1, 14)}
STAGES = ("gate3", "gate4", "product")
STATUSES = {"IN_PROGRESS", "BLOCKED", "PAUSED", "SCOPE_COMPLETE"}
KINDS = {"design", "prototype", "plan", "mock", "product", "deployment", "business_acceptance"}


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def mapping_ids(record):
    refs = record.get("requirements")
    if not isinstance(refs, list):
        return set()
    return {row["id"] for row in refs if isinstance(row, dict) and nonempty(row.get("id"))}


def validate(record, complete_stage=None):
    if not isinstance(record, dict):
        return ["工作紀錄須為 JSON 物件"]
    errors = []
    stage = record.get("stage")
    status = record.get("scope_status")
    complete = status == "SCOPE_COMPLETE"
    if stage not in STAGES:
        errors.append("stage 無效")
    if not nonempty(status) or status not in STATUSES:
        errors.append("scope_status 無效")
    if complete_stage and (stage != complete_stage or not complete):
        errors.append(f"工作尚未完成指定階段 {complete_stage}")
    required = ["work_id"]
    if status == "BLOCKED":
        required.append("blocker")
    if complete:
        required.extend(("source_revision", "source_approval_ref", "actor", "condition", "action", "expected",
                         "counterexample", "owner", "reviewer", "candidate_revision"))
        if stage in ("gate4", "product"):
            required.extend(("packet_id", "acceptance_command"))
        if stage == "product":
            required.extend(("change_id", "execution_authorization_ref"))
    errors.extend(f"缺少 {key}" for key in required if not nonempty(record.get(key)))
    if complete and nonempty(record.get("owner")) and nonempty(record.get("reviewer")):
        if record["owner"].strip().casefold() == record["reviewer"].strip().casefold():
            errors.append("負責人與獨立驗證者相同")

    if complete or "effect" in record:
        effect = record.get("effect")
        if effect not in ("business_write", "read", "local", "internal"):
            errors.append("缺少有效的 effect")
        if effect == "business_write":
            contract = record.get("write_contract")
            if not isinstance(contract, dict) or not all(nonempty(contract.get(k)) for k in ("operation_ref", "authorization_ref", "persistence_ref")):
                errors.append("業務寫入缺少操作、伺服器授權或持久化契約")

    for key in ("categories", "contract_refs", "requirements"):
        if key not in record and not complete:
            continue
        values = record.get(key)
        if not isinstance(values, list) or not values:
            errors.append(f"{key} 須為非空清單")
            continue
        for value in values:
            if key == "requirements":
                if not isinstance(value, dict) or not all(nonempty(value.get(k)) for k in ("id", "ref")):
                    errors.append("需求須有 id 與原文 ref")
            elif not nonempty(value) or (key == "categories" and value not in CATEGORIES):
                errors.append(f"{key} 有無效值")
    evidence = record.get("evidence", [])
    if not isinstance(evidence, list):
        return errors + ["evidence 須為清單"]
    current = []
    for entry in evidence:
        if not isinstance(entry, dict) or not all(nonempty(entry.get(k)) for k in ("kind", "case", "revision", "ref", "result")):
            errors.append("證據須有 kind、case、revision、ref 與 result")
            continue
        if entry["kind"] not in KINDS or entry["case"] not in ("positive", "negative", "review") or entry["result"] not in ("pass", "fail", "not_run"):
            errors.append("證據類型、案例或結果無效")
            continue
        if "viewports" in entry:
            views = entry["viewports"]
            if not isinstance(views, list) or not views or any(v not in ("desktop", "tablet", "phone") for v in views):
                errors.append("viewports 須列出實際測試的桌機、平板或手機")
                continue
        if entry["revision"] == record.get("candidate_revision"):
            current.append(entry)
    if complete and stage in STAGES:
        required_kinds = {"gate3": {"design"}, "gate4": {"plan"}, "product": {"product"}}[stage]
        categories = record.get("categories")
        if stage == "gate3" and isinstance(categories, list) and any(nonempty(v) and v.startswith("UX-") for v in categories):
            required_kinds.add("prototype")
        applicable = [e for e in current if e["kind"] in required_kinds]
        if any(e["result"] != "pass" for e in applicable):
            errors.append("本版本仍有失敗或未執行的階段證據")
        passed = [e for e in applicable if e["result"] == "pass"]
        for kind in sorted(required_kinds - {e["kind"] for e in passed}):
            errors.append(f"缺少本版本通過的 {kind} 證據")
        if "prototype" in required_kinds:
            prototypes = [e for e in passed if e["kind"] == "prototype"]
            views = {v for e in prototypes for v in e.get("viewports", [])}
            if views != {"desktop", "tablet", "phone"}:
                errors.append("UI 原型缺少同版桌機、平板或手機的操作證據")
            if not {"positive", "negative"} <= {e["case"] for e in prototypes}:
                errors.append("UI 原型缺少正例或反例的操作紀錄")
        if stage == "product" and not {"positive", "negative"} <= {e["case"] for e in passed}:
            errors.append("產品需要同版實際正例與反例")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", type=Path, nargs="+")
    parser.add_argument("--requirements", type=Path, help="從已核准 RTM 匯出，每行一個需求編號")
    parser.add_argument("--complete-stage", choices=STAGES, help="檢查所有工作已完成指定階段")
    args = parser.parse_args()
    errors, work_ids, mapped = [], set(), set()
    for path in args.files:
        try:
            record = json.loads(path.read_text(encoding="utf-8-sig"))
        except (OSError, ValueError) as exc:
            errors.append(f"{path}: {exc}")
            continue
        errors.extend(f"{path}: {msg}" for msg in validate(record, args.complete_stage))
        if isinstance(record, dict):
            work_id = record.get("work_id")
            if nonempty(work_id):
                if work_id in work_ids:
                    errors.append(f"{path}: 工作編號重複 {work_id}")
                work_ids.add(work_id)
            mapped.update(mapping_ids(record))
    if args.requirements:
        try:
            required = {v.strip() for v in args.requirements.read_text(encoding="utf-8-sig").splitlines() if v.strip()}
            if not required:
                errors.append("核准需求清單為空")
            for value in sorted(required - mapped):
                errors.append(f"需求缺少工作對應 {value}")
            for value in sorted(mapped - required):
                errors.append(f"工作引用未列於核准清單的需求 {value}")
        except (OSError, ValueError) as exc:
            errors.append(str(exc))
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"格式與交叉檢查通過，共 {len(work_ids)} 項工作，對應 {len(mapped)} 個需求")
    return 0


if __name__ == "__main__":
    sys.exit(main())

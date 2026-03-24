import json
import os
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from issues.models import Reporter, Issue, CriticalIssue, LowPriorityIssue

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPORTERS_FILE = os.path.join(BASE_DIR, 'reporters.json')
ISSUES_FILE = os.path.join(BASE_DIR, 'issues.json')


def _read_json(filepath):
    if not os.path.exists(filepath):
        return []
    with open(filepath, 'r') as f:
        return json.load(f)


def _write_json(filepath, data):
    with open(filepath, 'w') as f:
        json.dump(data, f, indent=2)


@csrf_exempt
@require_http_methods(["GET", "POST"])
def reporters(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            reporter = Reporter(
                id=data['id'],
                name=data['name'],
                email=data['email'],
                team=data['team'],
            )
            reporter.validate()

            reporters_list = _read_json(REPORTERS_FILE)
            reporters_list.append(reporter.to_dict())
            _write_json(REPORTERS_FILE, reporters_list)

            return JsonResponse(reporter.to_dict(), status=201)
        except ValueError as e:
            return JsonResponse({'error': str(e)}, status=400)
        except (KeyError, json.JSONDecodeError) as e:
            return JsonResponse({'error': str(e)}, status=400)

    # GET
    reporters_list = _read_json(REPORTERS_FILE)
    reporter_id = request.GET.get('id')

    if reporter_id:
        reporter_id = int(reporter_id)
        for reporter in reporters_list:
            if reporter['id'] == reporter_id:
                return JsonResponse(reporter, status=200)
        return JsonResponse({'error': 'Reporter not found'}, status=404)

    return JsonResponse(reporters_list, safe=False, status=200)


@csrf_exempt
@require_http_methods(["GET", "POST"])
def issues(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)

            args = (
                data['id'],
                data['title'],
                data['description'],
                data['status'],
                data['priority'],
                data['reporter_id'],
            )

            if data['priority'] == 'critical':
                issue = CriticalIssue(*args)
            elif data['priority'] == 'low':
                issue = LowPriorityIssue(*args)
            else:
                issue = Issue(*args)

            issue.validate()

            issues_list = _read_json(ISSUES_FILE)
            issues_list.append(issue.to_dict())
            _write_json(ISSUES_FILE, issues_list)

            response_data = issue.to_dict()
            response_data['message'] = issue.describe()
            return JsonResponse(response_data, status=201)
        except ValueError as e:
            return JsonResponse({'error': str(e)}, status=400)
        except (KeyError, json.JSONDecodeError) as e:
            return JsonResponse({'error': str(e)}, status=400)

    # GET
    issues_list = _read_json(ISSUES_FILE)
    issue_id = request.GET.get('id')
    status = request.GET.get('status')

    if issue_id:
        issue_id = int(issue_id)
        for issue in issues_list:
            if issue['id'] == issue_id:
                return JsonResponse(issue, status=200)
        return JsonResponse({'error': 'Issue not found'}, status=404)

    if status:
        filtered = [issue for issue in issues_list if issue['status'] == status]
        return JsonResponse(filtered, safe=False, status=200)

    return JsonResponse(issues_list, safe=False, status=200)

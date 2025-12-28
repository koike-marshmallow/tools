import argparse
from datetime import datetime, timedelta

WEEKDAYS_JAPANESE = ['月', '火', '水', '木', '金', '土', '日']
TIME_SLOTS = ["朝(10:00-12:00)", "昼(13:00-17:00)", "夜(21:00-23:00)"]


def generate_schedule(**kwargs):
    # 開始日と終了日のチェック
    start_date = kwargs.get("start_date")
    start_date = start_date if start_date is not None else datetime.now().date() + timedelta(days=1)
    end_date = kwargs.get("end_date")
    end_date = end_date if end_date is not None else start_date + timedelta(days=14)
    print(type(start_date), type(end_date))
    if start_date > end_date:
        raise ValueError("エラー: 開始日が終了日より後の日付になっています。")
    # 日付候補の生成
    current_date = start_date
    while current_date <= end_date:
        date_str = "{}/{}({})".format(
            current_date.month,
            current_date.day,
            WEEKDAYS_JAPANESE[current_date.weekday()],
        )
        for t_slot in TIME_SLOTS:
            yield "{} {}".format(date_str, t_slot)
        current_date += timedelta(days=1)


def main():
    # コマンドライン引数のパース
    parser = argparse.ArgumentParser(
        description="指定された期間内の日付と時間帯のスケジュール候補を生成します。",
    )
    parser.add_argument(
        "--start-date",
        type=str,
        required=False,
        help="開始日を指定します (形式: YYYY-MM-DD)\nデフォルトは明日の日付です。",
    )
    parser.add_argument(
        "--end-date",
        type=str,
        required=False,
        help="終了日を指定します (形式: YYYY-MM-DD)\nデフォルトは開始日から2週間後です。",
    )
    args = parser.parse_args()
    # 引数チェック/変換
    try:
        start_at = datetime.strptime(args.start_date, r"%Y-%m-%d").date() if args.start_date is not None else None
        end_at = datetime.strptime(args.end_date, r"%Y-%m-%d").date() if args.end_date is not None else None
    except ValueError:
        print("エラー: 日付の形式が正しくありません。YYYY-MM-DD 形式で指定してください。")
        return
    # スケジュールの生成と表示
    for item in generate_schedule(start_date=start_at, end_date=end_at):
        print(item)


if __name__ == "__main__":
    main()

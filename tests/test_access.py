"""Run from the repository root: python -m unittest discover -s tests"""

import os
import sqlite3
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
os.environ['BOT_TOKEN'] = '1:test'
os.environ['ADMIN_IDS'] = '1, 2'
_tmp = tempfile.TemporaryDirectory()
os.chdir(_tmp.name)  # the bot keeps user_data.db in the current directory

import database  # noqa: E402
import main  # noqa: E402

ADMIN, BANNED, NEW = 1, 666, 777


def message(user_id, text='', chat_id=None, chat_type='private'):
    return SimpleNamespace(
        from_user=SimpleNamespace(id=user_id, first_name='Name'),
        chat=SimpleNamespace(id=chat_id or user_id, type=chat_type), message_id=5, text=text)


class Access(unittest.TestCase):
    def setUp(self):
        database.drop_database()
        database.create_database()
        database.add_to_blacklist(BANNED, 'Banned')
        for name in ('send_message', 'delete_message', 'register_next_step_handler'):
            patcher = mock.patch.object(main.bot, name)
            setattr(self, name, patcher.start())
            self.addCleanup(patcher.stop)
        member = SimpleNamespace(user=SimpleNamespace(first_name='Name'))
        patcher = mock.patch.object(main.bot, 'get_chat_member', return_value=member)
        patcher.start()
        self.addCleanup(patcher.stop)

    def last_text(self):
        return self.send_message.call_args.args[1]

    def test_non_admin_cannot_list_or_start_changes(self):
        for handler in (main.handle_show_users, main.add_to_whitelist_command,
                        main.add_to_blacklist_command):
            handler(message(BANNED))
            self.assertIn('admins only', self.last_text())
        self.register_next_step_handler.assert_not_called()

    def test_non_admin_cannot_answer_an_admins_prompt(self):
        main.add_to_whitelist(message(BANNED, str(BANNED), chat_id=-5, chat_type='group'), ADMIN)
        main.add_to_blacklist(message(BANNED, str(ADMIN), chat_id=-5, chat_type='group'), ADMIN, 'A')
        self.assertTrue(database.is_user_in_blacklist(BANNED))
        self.assertFalse(database.is_user_in_blacklist(ADMIN))

    def test_admin_can_manage(self):
        main.add_to_whitelist(message(ADMIN, str(BANNED)), ADMIN)
        self.assertTrue(database.is_user_in_whitelist(BANNED))
        self.assertFalse(database.is_user_in_blacklist(BANNED))
        main.handle_show_users(message(ADMIN))
        self.assertIn(str(BANNED), self.last_text())

    def test_clear_in_a_group_is_admin_only(self):
        main.handle_clear(message(NEW, chat_id=-5, chat_type='group'))
        self.delete_message.assert_not_called()
        main.handle_clear(message(ADMIN, chat_id=-5, chat_type='group'))
        self.delete_message.assert_called()

    def test_start(self):
        main.handle_start(message(NEW))
        self.assertEqual(self.last_text(), 'Choose an option')
        self.assertTrue(database.is_user_in_whitelist(NEW))
        main.handle_start(message(BANNED))
        self.assertIn('not authorised', self.last_text())

    def test_repeated_add_keeps_one_row(self):
        for _ in range(3):
            database.add_to_whitelist(NEW, 'Name')
        database.add_to_blacklist(NEW, 'Name')
        self.assertEqual([u for u in main.get_users() if u[0] == NEW], [(NEW, 'blacklist', 'Name')])

    def test_old_database_with_duplicates_is_cleaned(self):
        conn = sqlite3.connect('user_data.db')
        conn.execute('DROP INDEX idx_users_user_id')
        conn.executemany('INSERT INTO users (user_id, first_name, status) VALUES (?, ?, ?)',
                         [(NEW, 'Old', 'whitelist'), (NEW, 'New', 'whitelist')])
        conn.commit()
        conn.close()
        database.create_database()
        self.assertEqual([u for u in main.get_users() if u[0] == NEW], [(NEW, 'whitelist', 'New')])


if __name__ == '__main__':
    unittest.main()

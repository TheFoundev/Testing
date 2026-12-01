<?php
class Config {
    static $db = null;
    static $user = null;
    static $pass = null;
    static $host = null;

    static function initialize() {
        self::$db = getenv('DB_NAME') ?: 'database';
        self::$user = getenv('DB_USER') ?: 'sqli_lab';
        self::$pass = getenv('DB_PASSWORD') ?: '';
        self::$host = getenv('DB_HOST') ?: 'db';
    }
}
Config::initialize();
?>

from particle_life.cli import main


def test_cli_runs_without_window(capsys):
    main(["--particles", "20", "--steps", "3", "--seed", "1"])
    output = capsys.readouterr().out
    assert "3 Schritte mit 20 Partikeln" in output


def test_cli_with_same_seed_gives_same_result(capsys):
    main(["--particles", "20", "--steps", "3", "--seed", "5"])
    first = capsys.readouterr().out.splitlines()[1]
    main(["--particles", "20", "--steps", "3", "--seed", "5"])
    second = capsys.readouterr().out.splitlines()[1]
    assert first == second

-- ============================================================
-- TABLAS MAESTRAS (sin cambios)
-- ============================================================

CREATE TABLE mae_trabajadores (
    id            SERIAL PRIMARY KEY,
    dni           VARCHAR(8)   NOT NULL UNIQUE,
    nombre        VARCHAR(80)  NOT NULL,
    apellido      VARCHAR(80)  NOT NULL,
    password_hash VARCHAR(256) NOT NULL,
    activo        BOOLEAN      NOT NULL DEFAULT TRUE,
    creado_en     TIMESTAMP    NOT NULL DEFAULT NOW()
);

CREATE TABLE mae_proveedores (
    id        SERIAL PRIMARY KEY,
    nombre    VARCHAR(150) NOT NULL UNIQUE,
    telefono  VARCHAR(20)  NULL,
    direccion TEXT         NULL,
    activo    BOOLEAN      NOT NULL DEFAULT TRUE,
    creado_en TIMESTAMP    NOT NULL DEFAULT NOW()
);

CREATE TABLE mae_productos (
    id            SERIAL PRIMARY KEY,
    nombre        VARCHAR(150)  NOT NULL UNIQUE,
    descripcion   TEXT          NULL,
    categoria     VARCHAR(80)   NOT NULL,
    marca         VARCHAR(80)   NULL,
    precio_compra NUMERIC(12,2) NOT NULL CHECK (precio_compra > 0),
    moneda        VARCHAR(10)   NOT NULL DEFAULT 'PEN',
    stock         INTEGER       NOT NULL DEFAULT 0 CHECK (stock >= 0),
    imagen_url    VARCHAR(255)  NULL,
    activo        BOOLEAN       NOT NULL DEFAULT TRUE,
    creado_en     TIMESTAMP     NOT NULL DEFAULT NOW()
);

-- ============================================================
-- TABLA TRANSACCIONAL
-- ============================================================

CREATE TABLE trs_movimientos_stock (
    id            SERIAL PRIMARY KEY,
    producto_id   INTEGER      NOT NULL REFERENCES mae_productos(id),
    proveedor_id  INTEGER      NULL REFERENCES mae_proveedores(id),
    tipo          VARCHAR(10)  NOT NULL CHECK (tipo IN ('entrada', 'salida')),
    cantidad      INTEGER      NOT NULL CHECK (cantidad > 0),
    stock_despues INTEGER      NOT NULL,
    notas         TEXT         NULL,
    fecha         TIMESTAMP    NOT NULL DEFAULT NOW()
);

-- ============================================================
-- TRIGGER (sin cambios)
-- ============================================================

CREATE OR REPLACE FUNCTION fn_registrar_movimiento_stock()
RETURNS TRIGGER AS $$
DECLARE
    v_cantidad   INTEGER;
    v_tipo       VARCHAR(10);
    v_diferencia INTEGER;
BEGIN
    v_diferencia := NEW.stock - OLD.stock;

    IF v_diferencia = 0 THEN
        RETURN NEW;
    END IF;

    IF v_diferencia > 0 THEN
        v_tipo     := 'entrada';
        v_cantidad := v_diferencia;
    ELSE
        v_tipo     := 'salida';
        v_cantidad := ABS(v_diferencia);
    END IF;

    INSERT INTO trs_movimientos_stock (
        producto_id,
        tipo,
        cantidad,
        stock_despues,
        notas
    ) VALUES (
        NEW.id,
        v_tipo,
        v_cantidad,
        NEW.stock,
        NULL
    );

    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trg_movimiento_stock
AFTER UPDATE OF stock ON mae_productos
FOR EACH ROW
EXECUTE FUNCTION fn_registrar_movimiento_stock();

INSERT INTO mae_trabajadores (
    dni,
    nombre,
    apellido,
    password_hash
) VALUES (
    '71376979',
    'Grossman',
    'Bejarano Yato',
    'scrypt:32768:8:1$DiQHptBkIxCITV8C$289bfabc82ebf62cb3a35c2bbbbcb6d4a3d5ef5cf937157c854955635dd780af97ac75ca6ceb9fe04b8b08ff95761626c3387a0521d74f2fd72ba51788bf4f21'
);
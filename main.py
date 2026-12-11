import os


def main():
    input_name = os.listdir('/input')[0]
    with open('/input/' + input_name, 'rb') as source:
        values = list(map(int, source.read().split()))

    n = values[0]
    m = values[1]
    edges = []
    pos = 2
    end = 2 + 3 * m
    while pos < end:
        u = values[pos]
        v = values[pos + 1]
        w = values[pos + 2]
        edges.append((w, u, v))
        pos += 3

    edges.sort()
    parent = list(range(n))
    size = [1] * n
    components = n
    total = 0

    for w, u, v in edges:
        if u == v:
            continue

        ru = u
        while parent[ru] != ru:
            ru = parent[ru]
        while parent[u] != u:
            next_u = parent[u]
            parent[u] = ru
            u = next_u

        rv = v
        while parent[rv] != rv:
            rv = parent[rv]
        while parent[v] != v:
            next_v = parent[v]
            parent[v] = rv
            v = next_v

        if ru == rv:
            continue
        if size[ru] < size[rv]:
            ru, rv = rv, ru
        parent[rv] = ru
        size[ru] += size[rv]
        total += w
        components -= 1
        if components == 1:
            break

    answer = str(total if components == 1 else -1)
    output_name = input_name[:-3] + '.out' if input_name.endswith('.in') else input_name + '.out'
    with open('/output/' + output_name, 'w') as destination:
        destination.write(answer + '\n')


if __name__ == '__main__':
    main()
